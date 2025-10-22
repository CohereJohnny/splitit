"""
PDF analysis module for extracting information about PDF files.
"""
import os
from pathlib import Path
from typing import Dict, Any

from PyPDF2 import PdfReader
from PyPDF2.errors import PdfReadError


def analyze_pdf(file_path: str) -> Dict[str, Any]:
    """
    Analyze a PDF file and extract key information.

    Args:
        file_path: Path to the PDF file

    Returns:
        Dictionary containing:
            - page_count: Total number of pages
            - file_size_bytes: File size in bytes
            - file_size_mb: File size in megabytes
            - is_encrypted: Whether the PDF is encrypted

    Raises:
        FileNotFoundError: If file doesn't exist
        PdfReadError: If file is not a valid PDF
        ValueError: If PDF is encrypted
    """
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    # Get file size
    file_size_bytes = os.path.getsize(file_path)
    file_size_mb = file_size_bytes / (1024 * 1024)

    # Try to read the PDF
    try:
        reader = PdfReader(file_path)

        # Check if encrypted
        if reader.is_encrypted:
            raise ValueError("Encrypted PDF not supported")

        page_count = len(reader.pages)

        return {
            "page_count": page_count,
            "file_size_bytes": file_size_bytes,
            "file_size_mb": file_size_mb,
            "is_encrypted": False,
        }

    except PdfReadError as e:
        raise PdfReadError(f"Invalid PDF file: {file_path}") from e
    except Exception as e:
        # Catch any other errors and provide context
        if "encrypted" in str(e).lower():
            raise ValueError("Encrypted PDF not supported") from e
        raise


def estimate_page_size_mb(file_path: str, page_count: int) -> float:
    """
    Estimate the average size per page in MB.

    Args:
        file_path: Path to the PDF file
        page_count: Total number of pages

    Returns:
        Average size per page in megabytes
    """
    file_size_bytes = os.path.getsize(file_path)
    file_size_mb = file_size_bytes / (1024 * 1024)

    if page_count == 0:
        return 0.0

    return file_size_mb / page_count

