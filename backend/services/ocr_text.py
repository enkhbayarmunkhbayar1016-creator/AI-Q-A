from PIL import Image, ImageOps
import pytesseract


class OCRUnavailableError(RuntimeError):
    pass


def extract_text_from_image(
    pil_img: Image.Image, *, page_segmentation_mode: int = 6, require_mongolian: bool = False
) -> str:
    w, h = pil_img.size
    if w < 1000:
        scale = 1000 / w
        pil_img = pil_img.resize((int(w * scale), int(h * scale)), Image.LANCZOS)
    gray = ImageOps.exif_transpose(pil_img).convert("L")
    try:
        available = set(pytesseract.get_languages(config=""))
    except (pytesseract.TesseractError, pytesseract.TesseractNotFoundError) as exc:
        raise OCRUnavailableError("Tesseract OCR-ийг ажиллуулж чадсангүй.") from exc
    if require_mongolian and not {"mon", "eng"}.issubset(available):
        raise OCRUnavailableError("Tesseract-ийн Монгол (mon) болон Англи (eng) хэлний өгөгдөл шаардлагатай.")
    languages = [lang for lang in ("mon", "rus", "eng") if lang in available]
    if not languages:
        raise OCRUnavailableError("Tesseract-ийн хэлний өгөгдөл олдсонгүй.")
    try:
        return pytesseract.image_to_string(
            gray, lang="+".join(languages), config=f"--psm {page_segmentation_mode} --oem 3",
            timeout=60,
        ).strip()
    except (pytesseract.TesseractError, pytesseract.TesseractNotFoundError, RuntimeError) as exc:
        raise OCRUnavailableError("OCR текст уншихад алдаа гарлаа.") from exc
