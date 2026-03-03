import os
import subprocess
from PyPDF2 import PdfReader, PdfWriter
from pdf2docx import Converter


def word_to_pdf(input_path: str, output_path: str):
    """Convert a .docx file to PDF using LibreOffice (headless mode).
    Requires LibreOffice to be installed on the system.
    """
    output_dir = os.path.dirname(output_path) or '.'
    try:
        # Use LibreOffice headless conversion
        subprocess.run([
            'soffice', '--headless', '--convert-to', 'pdf',
            '--outdir', output_dir, input_path
        ], check=True, capture_output=True, timeout=60)
    except FileNotFoundError:
        raise ValueError(
            "LibreOffice is not installed. Please install LibreOffice to convert Word documents to PDF. "
            "Download from: https://www.libreoffice.org/download/"
        )
    except subprocess.CalledProcessError as e:
        raise ValueError(f"LibreOffice conversion failed: {e.stderr.decode()}")


def pdf_to_word(input_path: str, output_path: str):
    """Convert a PDF file to a .docx using pdf2docx.
    """
    converter = Converter(input_path)
    converter.convert(output_path, start=0, end=None)
    converter.close()


def merge_pdfs(input_paths: list[str], output_path: str):
    """Merge multiple PDFs into a single PDF.
    """
    writer = PdfWriter()
    for path in input_paths:
        reader = PdfReader(path)
        for page in reader.pages:
            writer.add_page(page)
    with open(output_path, "wb") as out:
        writer.write(out)


def unlock_pdf(input_path: str, output_path: str, password: str = ""):
    """Remove password protection from a PDF. If no password is provided
    the function will attempt to open anyway (useful for empty passphrases).
    """
    reader = PdfReader(input_path)
    if reader.is_encrypted:
        try:
            reader.decrypt(password)
        except Exception:
            raise ValueError("Failed to decrypt PDF - wrong password?")
    writer = PdfWriter()
    for page in reader.pages:
        writer.add_page(page)
    with open(output_path, "wb") as out:
        writer.write(out)


def split_pdf(input_path: str, output_path: str, start_page: int = 0, end_page: int | None = None):
    """Extract a range of pages from a PDF (0-indexed, end_page exclusive)."""
    reader = PdfReader(input_path)
    writer = PdfWriter()
    num_pages = len(reader.pages)
    if end_page is None or end_page > num_pages:
        end_page = num_pages
    for i in range(start_page, end_page):
        writer.add_page(reader.pages[i])
    with open(output_path, "wb") as out:
        writer.write(out)


def rotate_pdf(input_path: str, output_path: str, angle: int, pages: list[int] | None = None):
    """Rotate specified pages (or all) by angle degrees clockwise."""
    reader = PdfReader(input_path)
    writer = PdfWriter()
    num_pages = len(reader.pages)
    if pages is None:
        pages = list(range(num_pages))
    for idx, page in enumerate(reader.pages):
        if idx in pages:
            page.rotate_clockwise(angle)
        writer.add_page(page)
    with open(output_path, "wb") as out:
        writer.write(out)


def compress_pdf(input_path: str, output_path: str):
    """Write the same PDF back out with content streams compressed where possible."""
    reader = PdfReader(input_path)
    writer = PdfWriter()
    for page in reader.pages:
        try:
            page.compress_content_streams()
        except Exception:
            pass
        writer.add_page(page)
    with open(output_path, "wb") as out:
        writer.write(out)


def watermark_pdf(input_path: str, watermark_path: str, output_path: str, position: str = "center"):
    """Apply a watermark PDF to each page of the document.
    Only the first page of watermark_path is used. Position is ignored for now.
    """
    reader = PdfReader(input_path)
    watermark_reader = PdfReader(watermark_path)
    watermark_page = watermark_reader.pages[0]
    writer = PdfWriter()
    for page in reader.pages:
        page.merge_page(watermark_page)
        writer.add_page(page)
    with open(output_path, "wb") as out:
        writer.write(out)
