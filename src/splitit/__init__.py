"""
Splitit - CLI utility for splitting large PDF files into smaller chunks.

This package provides functionality to split PDF files based on:
- Maximum file size (--max-size)
- Maximum pages per file (--max-pages)
"""

__version__ = "0.1.0"

from .pdf_analyzer import analyze_pdf, estimate_page_size_mb
from .splitter import split_pdf, SplitStrategy

__all__ = [
    "analyze_pdf",
    "estimate_page_size_mb",
    "split_pdf",
    "SplitStrategy",
]
