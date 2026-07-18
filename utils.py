import os
import re
import logging
from pathlib import Path
from PyPDF2 import PdfReader

# Configure Logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

def ensure_directories():
    """Ensure all required directories exist."""
    dirs = ["uploads", "generated_cvs", "reports", "assets"]
    for d in dirs:
        Path(d).mkdir(exist_ok=True)

def extract_text_from_pdf(pdf_path):
    """Extract text from a PDF file."""
    text = ""
    try:
        reader = PdfReader(pdf_path)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    except Exception as e:
        logger.error(f"Error extracting text from {pdf_path}: {e}")
        return None
    return text.strip()

def clean_text(text):
    """Clean and normalize text."""
    if not text:
        return ""
    # Remove special characters and multiple spaces
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[^\x00-\x7F]+', ' ', text)
    return text.strip().lower()

def parse_experience_years(text):
    """Try to estimate years of experience from text using regex."""
    patterns = [
        r'(\d+)\+?\s*years?',
        r'(\d+)\+?\s*yrs?',
        r'experience\s*of\s*(\d+)\+?\s*years?'
    ]
    years = 0
    for pattern in patterns:
        matches = re.findall(pattern, text, re.IGNORECASE)
        if matches:
            for match in matches:
                years = max(years, int(match))
    return years
