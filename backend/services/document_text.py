from io import BytesIO
from pathlib import Path
import subprocess
from zipfile import BadZipFile, ZipFile

from docx import Document
from docx.opc.exceptions import PackageNotFoundError
from docx.table import Table
from lxml.etree import XMLSyntaxError
from PIL import Image, UnidentifiedImageError
from pypdf import PdfReader
from pypdf.errors import PdfReadError

from .ocr_text import OCRUnavailableError, extract_text_from_image
from .qa import MAX_CONTEXT_CHARS


MAX_FILE_BYTES = 10 * 1024 * 1024
MAX_DOCX_UNCOMPRESSED_BYTES = 20 * 1024 * 1024
MAX_PDF_PAGES = 100
MAX_IMAGE_PIXELS = 20_000_000


class DocumentInputError(ValueError):
    pass


class DocumentServiceError(RuntimeError):
    pass


def _run_pdf_command(command: list[str], data: bytes) -> bytes:
    try:
        return subprocess.run(command, input=data, capture_output=True, check=True, timeout=60).stdout
    except FileNotFoundError as exc:
        raise DocumentServiceError("PDF уншихад Poppler хэрэгслүүдийг суулгах шаардлагатай.") from exc
    except subprocess.TimeoutExpired as exc:
        raise DocumentServiceError("PDF унших хугацаа хэтэрлээ.") from exc
    except subprocess.CalledProcessError as exc:
        raise DocumentInputError("PDF файлыг уншиж чадсангүй.") from exc


def _ocr_image(data: bytes, *, page_segmentation_mode: int) -> str:
    try:
        with Image.open(BytesIO(data)) as image:
            if image.width * image.height > MAX_IMAGE_PIXELS:
                raise DocumentInputError("Зургийн хэмжээ 20 сая пикселээс их байж болохгүй.")
            return extract_text_from_image(
                image, page_segmentation_mode=page_segmentation_mode, require_mongolian=True
            )
    except OCRUnavailableError as exc:
        raise DocumentServiceError(str(exc)) from exc
    except (UnidentifiedImageError, Image.DecompressionBombError, OSError) as exc:
        raise DocumentInputError("Зургийн файлыг уншиж чадсангүй.") from exc


def extract_document_text(filename: str, data: bytes) -> str:
    if not data:
        raise DocumentInputError("Файл хоосон байна.")
    if len(data) > MAX_FILE_BYTES:
        raise DocumentInputError("Файлын хэмжээ 10 MB-аас их байж болохгүй.")

    extension = Path(filename).suffix.lower()
    try:
        if extension == ".txt":
            text = data.decode("utf-8-sig")
        elif extension == ".pdf":
            reader = PdfReader(BytesIO(data))
            if reader.is_encrypted:
                raise DocumentInputError("Нууц үгтэй PDF файлыг унших боломжгүй.")
            if len(reader.pages) > MAX_PDF_PAGES:
                raise DocumentInputError("PDF файл 100 хуудаснаас их байж болохгүй.")
            extracted = _run_pdf_command(["pdftotext", "-enc", "UTF-8", "-layout", "-", "-"], data).decode("utf-8")
            page_texts = extracted.split("\f")
            if page_texts[-1] == "":
                page_texts.pop()
            if len(page_texts) != len(reader.pages):
                raise DocumentServiceError("PDF-ийн хуудсуудыг бүрэн уншиж чадсангүй.")
            pages = []
            total_length = 0
            for number, (page, extracted_page) in enumerate(zip(reader.pages, page_texts), 1):
                page_text = extracted_page.strip()
                if not page_text or (len(page_text) < 20 and len(page.images) > 0):
                    image = _run_pdf_command(
                        ["pdftoppm", "-f", str(number), "-l", str(number),
                         "-scale-to", "2500", "-singlefile", "-png"],
                        data,
                    )
                    page_text = _ocr_image(image, page_segmentation_mode=3)
                if not page_text:
                    raise DocumentInputError(
                        f"PDF-ийн {number}-р хуудаснаас текст олдсонгүй. "
                        "Хуудас хоосон эсвэл OCR текст таньж чадсангүй."
                    )
                total_length += len(page_text) + bool(pages)
                if total_length > MAX_CONTEXT_CHARS:
                    raise DocumentInputError(f"Файлын текст {MAX_CONTEXT_CHARS:,} тэмдэгтээс урт байна.")
                pages.append(page_text)
            text = "\n".join(pages)
        elif extension in {".png", ".jpg", ".jpeg", ".webp"}:
            text = _ocr_image(data, page_segmentation_mode=3)
        elif extension == ".docx":
            with ZipFile(BytesIO(data)) as archive:
                if sum(item.file_size for item in archive.infolist()) > MAX_DOCX_UNCOMPRESSED_BYTES:
                    raise DocumentInputError("Word файлын задласан хэмжээ хэт их байна.")
                if any(item.flag_bits & 1 for item in archive.infolist()):
                    raise DocumentInputError("Нууц үгтэй Word файлыг унших боломжгүй.")
            document = Document(BytesIO(data))
            blocks = []
            for block in document.iter_inner_content():
                if isinstance(block, Table):
                    blocks.extend("\t".join(cell.text for cell in row.cells) for row in block.rows)
                else:
                    blocks.append(block.text)
            text = "\n".join(blocks)
        else:
            raise DocumentInputError("PDF, DOCX, UTF-8 TXT эсвэл PNG/JPG/WebP зураг оруулна уу.")
    except UnicodeDecodeError as exc:
        raise DocumentInputError("TXT файлыг UTF-8 кодчиллоор хадгална уу.") from exc
    except DocumentInputError:
        raise
    except (PdfReadError, PackageNotFoundError, BadZipFile, XMLSyntaxError, EOFError, ValueError, KeyError) as exc:
        raise DocumentInputError("Файлыг уншиж чадсангүй. Файл гэмтсэн эсэхийг шалгана уу.") from exc

    text = text.strip()
    if not text:
        raise DocumentInputError("Файлаас текст олдсонгүй.")
    if len(text) > MAX_CONTEXT_CHARS:
        raise DocumentInputError(f"Файлын текст {MAX_CONTEXT_CHARS:,} тэмдэгтээс урт байна.")
    return text
