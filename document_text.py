from io import BytesIO
from pathlib import Path
from zipfile import BadZipFile, ZipFile

from docx import Document
from docx.opc.exceptions import PackageNotFoundError
from docx.table import Table
from lxml.etree import XMLSyntaxError
from pypdf import PdfReader
from pypdf.errors import PdfReadError

from qa import MAX_CONTEXT_CHARS


MAX_FILE_BYTES = 10 * 1024 * 1024
MAX_DOCX_UNCOMPRESSED_BYTES = 20 * 1024 * 1024


class DocumentInputError(ValueError):
    pass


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
            pages = []
            total_length = 0
            for number, page in enumerate(reader.pages, 1):
                page_text = page.extract_text().strip()
                if not page_text:
                    raise DocumentInputError(
                        f"PDF-ийн {number}-р хуудаснаас текст олдсонгүй. "
                        "Хоосон эсвэл скан зурагтай хуудсыг эхлээд текст болгоно уу."
                    )
                total_length += len(page_text) + bool(pages)
                if total_length > MAX_CONTEXT_CHARS:
                    raise DocumentInputError("Файлын текст 20,000 тэмдэгтээс урт байна.")
                pages.append(page_text)
            text = "\n".join(pages)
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
            raise DocumentInputError("Зөвхөн PDF, DOCX эсвэл UTF-8 TXT файл оруулна уу.")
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
        raise DocumentInputError("Файлын текст 20,000 тэмдэгтээс урт байна.")
    return text
