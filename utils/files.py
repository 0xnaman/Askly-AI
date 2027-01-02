"""Reading, converting and resizing files."""
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile
from io import BytesIO

from docx import Document
from PIL import Image, ImageOps
from pypdf import PdfReader, PdfWriter

from utils.safe import UserError

Image.MAX_IMAGE_PIXELS = 30_000_000  # very large pictures would crash the server

# --- Convert & Resize Helpers ---
def _save_pdf_writer(writer) -> bytes:
    out = BytesIO()
    writer.write(out)
    return out.getvalue()

def _convert_office(data: bytes, ext: str) -> bytes:
    with tempfile.TemporaryDirectory() as folder:
        src = os.path.join(folder, "input." + ext)
        dst = os.path.join(folder, "input." + ("docx" if ext == "pdf" else "pdf"))
        with open(src, "wb") as f:
            f.write(data)
        if ext == "pdf":
            from pdf2docx import Converter
            converter = Converter(src)
            converter.convert(dst)
            converter.close()
        elif shutil.which("soffice"):
            subprocess.run(
                ["soffice", "--headless", "-env:UserInstallation=file://" + folder + "/profile",
                 "--convert-to", "pdf", "--outdir", folder, src],
                check=True, timeout=120,
            )
        elif os.name != "nt":
            raise UserError("Word → PDF abhi is website par available nahi hai.")
        else:
            code = "import sys; from docx2pdf import convert; convert(sys.argv[1], sys.argv[2])"
            subprocess.run([sys.executable, "-c", code, src, dst], check=True, timeout=120)
        with open(dst, "rb") as f:
            return f.read()

def _image_bytes(image: Image.Image, kind: str, quality: int = 90) -> bytes:
    if kind in ("JPEG", "PDF"):
        image = image.convert("RGBA")
        white = Image.new("RGBA", image.size, "white")
        image = Image.alpha_composite(white, image).convert("RGB")
    out = BytesIO()
    image.save(out, format=kind, quality=quality)
    return out.getvalue()

def _fit_image_kb(image: Image.Image, fmt: str, max_kb: int) -> bytes:
    if max_kb <= 0 or fmt == "PNG":
        return _image_bytes(image, fmt, quality=92)
    target = max_kb * 1024
    best = None
    for q in (92, 85, 78, 70, 62, 55, 48, 40, 32, 25, 18):
        data = _image_bytes(image, fmt, quality=q)
        best = data
        if len(data) <= target:
            return data
    return best

MAX_IMAGE_PAGES = 30  # more pages would use too much memory


def _pdf_to_images(data: bytes):
    """Every page as a JPG. One page gives a picture, many pages give a ZIP."""
    import pypdfium2 as pdfium

    document = pdfium.PdfDocument(data)
    try:
        if len(document) > MAX_IMAGE_PAGES:
            raise UserError(f"PDF mein {MAX_IMAGE_PAGES} se zyada pages hain. Pehle Split PDF se chhota karein.")
        pages = []
        for number in range(len(document)):
            page = document[number]
            scale = min(2.0, 3000 / max(page.get_size()))  # about 144 DPI, never huge
            pages.append(_image_bytes(page.render(scale=scale).to_pil(), "JPEG"))
    finally:
        document.close()
    if len(pages) == 1:
        return pages[0], "page-1.jpeg"
    out = BytesIO()
    with zipfile.ZipFile(out, "w") as archive:
        for number, image in enumerate(pages, 1):
            archive.writestr(f"page-{number}.jpeg", image)
    return out.getvalue(), "pages.zip"


def _convert_file(tool: str, files: list, quality: int):
    first = files[0]
    if tool == "PDF → Word":
        return _convert_office(first.getvalue(), "pdf"), "converted.docx"
    if tool == "Word → PDF":
        return _convert_office(first.getvalue(), "docx"), "converted.pdf"
    if tool == "PDF → Images":
        return _pdf_to_images(first.getvalue())
    if tool == "Images → PDF":
        pages = [ImageOps.exif_transpose(Image.open(f)).convert("RGB") for f in files]
        out = BytesIO()
        pages[0].save(out, format="PDF", save_all=True, append_images=pages[1:])
        return out.getvalue(), "images.pdf"
    if tool == "Merge PDF":
        writer = PdfWriter()
        for f in files:
            writer.append(BytesIO(f.getvalue()))
        return _save_pdf_writer(writer), "merged.pdf"
    if tool == "Compress PDF":
        writer = PdfWriter(clone_from=BytesIO(first.getvalue()))
        for p in writer.pages:
            for img in p.images:
                try:
                    img.replace(img.image, quality=quality)
                except Exception:
                    pass
            p.compress_content_streams()
        small = _save_pdf_writer(writer)
        return min(small, first.getvalue(), key=len), "compressed.pdf"
    kind = tool.split()[-1]
    return _image_bytes(Image.open(first), kind), "image." + kind.lower()

def _split_pdf_pages(data: bytes, start: int, end: int) -> bytes:
    reader, writer = PdfReader(BytesIO(data)), PdfWriter()
    for p in reader.pages[start - 1:end]:
        writer.add_page(p)
    return _save_pdf_writer(writer)

# --- File Helpers ---
def extract_pdf(file) -> str:
    reader = PdfReader(BytesIO(file.getvalue()))
    return "\n\n".join(p.extract_text() or "" for p in reader.pages).strip()

def extract_docx(file) -> str:
    doc = Document(BytesIO(file.getvalue()))
    return "\n".join(p.text for p in doc.paragraphs if p.text.strip())

def make_docx_bytes(content: str, title: str = "Askly AI Response") -> bytes:
    doc = Document()
    doc.add_heading(title, level=1)
    for line in content.splitlines():
        doc.add_paragraph(line)
    buf = BytesIO()
    doc.save(buf)
    return buf.getvalue()
