import io
import unittest
from unittest.mock import patch

from docx import Document
from PIL import Image
from pypdf import PdfWriter
from pypdf.generic import DecodedStreamObject, DictionaryObject, NameObject

from backend.services.document_text import DocumentInputError, MAX_FILE_BYTES, extract_document_text
from backend.services.qa import MAX_CONTEXT_CHARS


def make_pdf(text: str | None) -> bytes:
    writer = PdfWriter()
    page = writer.add_blank_page(width=200, height=200)
    if text is not None:
        font = DictionaryObject({
            NameObject("/Type"): NameObject("/Font"),
            NameObject("/Subtype"): NameObject("/Type1"),
            NameObject("/BaseFont"): NameObject("/Helvetica"),
        })
        page[NameObject("/Resources")] = DictionaryObject({
            NameObject("/Font"): DictionaryObject({NameObject("/F1"): writer._add_object(font)})
        })
        stream = DecodedStreamObject()
        stream.set_data(f"BT /F1 12 Tf 20 100 Td ({text}) Tj ET".encode("ascii"))
        page[NameObject("/Contents")] = writer._add_object(stream)
    output = io.BytesIO()
    writer.write(output)
    return output.getvalue()


class DocumentTextTests(unittest.TestCase):
    def test_extracts_txt_pdf_and_word_with_table(self):
        self.assertEqual(extract_document_text("test.txt", "Монгол".encode()), "Монгол")
        self.assertIn("Capital is Ulaanbaatar", extract_document_text("test.pdf", make_pdf("Capital is Ulaanbaatar")))

        doc = Document()
        doc.add_paragraph("Баримтын текст")
        table = doc.add_table(rows=1, cols=2)
        table.cell(0, 0).text = "Нийслэл"
        table.cell(0, 1).text = "Улаанбаатар"
        output = io.BytesIO()
        doc.save(output)
        self.assertEqual(
            extract_document_text("test.docx", output.getvalue()),
            "Баримтын текст\nНийслэл\tУлаанбаатар",
        )

    def test_rejects_bad_empty_and_unsupported_documents(self):
        for name, data in [
            ("file.txt", b""),
            ("file.txt", b"\xff"),
            ("file.pdf", b"not a pdf"),
            ("file.docx", b"not a docx"),
            ("file.pdf", make_pdf(None)),
            ("file.doc", b"old format"),
        ]:
            with self.subTest(name=name, data=data[:10]), self.assertRaises(DocumentInputError):
                extract_document_text(name, data)

    def test_rejects_large_files_and_context(self):
        with self.assertRaises(DocumentInputError):
            extract_document_text("file.txt", b"x" * (MAX_FILE_BYTES + 1))
        with self.assertRaises(DocumentInputError):
            extract_document_text("file.txt", b"x" * (MAX_CONTEXT_CHARS + 1))
        self.assertEqual(len(extract_document_text("file.txt", b"x" * MAX_CONTEXT_CHARS)), MAX_CONTEXT_CHARS)

    def test_rejects_password_protected_pdf(self):
        writer = PdfWriter()
        writer.add_blank_page(width=200, height=200)
        writer.encrypt("password")
        output = io.BytesIO()
        writer.write(output)
        with self.assertRaisesRegex(DocumentInputError, "Нууц үгтэй"):
            extract_document_text("file.pdf", output.getvalue())

    def test_scanned_pdf_and_image_use_ocr(self):
        image = Image.new("RGB", (200, 200), "white")
        for fmt, name in (("PDF", "scan.pdf"), ("PNG", "scan.png")):
            output = io.BytesIO()
            image.save(output, format=fmt)
            with self.subTest(name=name), patch(
                "backend.services.document_text.extract_text_from_image", return_value="Уншсан текст"
            ) as ocr:
                self.assertEqual(extract_document_text(name, output.getvalue()), "Уншсан текст")
                ocr.assert_called_once()

    def test_reports_missing_ocr_languages(self):
        from backend.services.ocr_text import OCRUnavailableError

        image = io.BytesIO()
        Image.new("RGB", (200, 200), "white").save(image, format="PNG")
        with patch(
            "backend.services.document_text.extract_text_from_image", side_effect=OCRUnavailableError("OCR шаардлагатай")
        ):
            from app import app

            with app.test_client() as client:
                response = client.post(
                    "/qa/document", data={"file": (io.BytesIO(image.getvalue()), "scan.png")}
                )
                self.assertEqual(response.status_code, 503)
                self.assertEqual(response.get_json()["error"], "OCR шаардлагатай")

    def test_pdf_text_follows_page_positions(self):
        writer = PdfWriter()
        page = writer.add_blank_page(width=200, height=200)
        font = DictionaryObject({
            NameObject("/Type"): NameObject("/Font"),
            NameObject("/Subtype"): NameObject("/Type1"),
            NameObject("/BaseFont"): NameObject("/Helvetica"),
        })
        page[NameObject("/Resources")] = DictionaryObject({
            NameObject("/Font"): DictionaryObject({NameObject("/F1"): writer._add_object(font)})
        })
        stream = DecodedStreamObject()
        stream.set_data(b"BT /F1 12 Tf 20 50 Td (Bottom line) Tj ET BT /F1 12 Tf 20 150 Td (Top line) Tj ET")
        page[NameObject("/Contents")] = writer._add_object(stream)
        output = io.BytesIO()
        writer.write(output)
        text = extract_document_text("position.pdf", output.getvalue())
        self.assertLess(text.index("Top line"), text.index("Bottom line"))

    def test_document_endpoint_and_question_flow(self):
        from app import app

        with app.test_client() as client:
            response = client.post(
                "/qa/document",
                data={"file": (io.BytesIO(b"The capital is Ulaanbaatar."), "context.txt")},
            )
            self.assertEqual(response.status_code, 200)
            context = response.get_json()["text"]
            with patch("app.qa_service.answer", return_value={"answer": "Ulaanbaatar", "confidence": 0.9}) as answer:
                result = client.post("/qa", json={"context": context, "question": "What is the capital?"})
            self.assertEqual(result.status_code, 200)
            self.assertEqual(result.get_json()["answer"], "Ulaanbaatar")
            answer.assert_called_once_with(context=context, question="What is the capital?")
            self.assertEqual(client.post("/qa/document", data={}).status_code, 400)
            self.assertEqual(
                client.post("/qa/document", data={"file": (io.BytesIO(b"bad"), "file.pdf")}).status_code,
                400,
            )


if __name__ == "__main__":
    unittest.main()
