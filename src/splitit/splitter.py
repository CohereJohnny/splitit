"""
PDF splitting module for dividing PDFs into smaller chunks.
"""
import os
from enum import Enum
from pathlib import Path
from typing import List, Dict, Any, Tuple

from PyPDF2 import PdfReader, PdfWriter


class SplitStrategy(Enum):
    """Enumeration of splitting strategies."""

    MAX_SIZE = "max_size"
    MAX_PAGES = "max_pages"


def calculate_split_points_by_size(
    file_path: str, page_count: int, max_size_mb: int
) -> List[Tuple[int, int]]:
    """
    Calculate split points based on maximum file size.

    Args:
        file_path: Path to the PDF file
        page_count: Total number of pages
        max_size_mb: Maximum size per output file in MB

    Returns:
        List of tuples (start_page, end_page) for each chunk (0-indexed, end exclusive)
    """
    # Get average page size
    file_size_bytes = os.path.getsize(file_path)
    file_size_mb = file_size_bytes / (1024 * 1024)
    avg_page_size_mb = file_size_mb / page_count if page_count > 0 else 0

    # Estimate pages per chunk
    if avg_page_size_mb > 0:
        pages_per_chunk = max(1, int(max_size_mb / avg_page_size_mb))
    else:
        pages_per_chunk = page_count

    # If a single page is larger than max_size, warn but continue
    if pages_per_chunk == 1 and avg_page_size_mb > max_size_mb:
        print(
            f"Warning: Average page size ({avg_page_size_mb:.2f}MB) exceeds max size ({max_size_mb}MB)"
        )
        print("Each page will become its own file.")

    # Calculate split points
    split_points = []
    start = 0
    while start < page_count:
        end = min(start + pages_per_chunk, page_count)
        split_points.append((start, end))
        start = end

    return split_points


def calculate_split_points_by_pages(
    page_count: int, max_pages: int
) -> List[Tuple[int, int]]:
    """
    Calculate split points based on maximum pages per file.

    Args:
        page_count: Total number of pages
        max_pages: Maximum pages per output file

    Returns:
        List of tuples (start_page, end_page) for each chunk (0-indexed, end exclusive)
    """
    split_points = []
    start = 0
    while start < page_count:
        end = min(start + max_pages, page_count)
        split_points.append((start, end))
        start = end

    return split_points


def generate_output_filename(
    input_path: str, part_number: int, total_parts: int
) -> str:
    """
    Generate output filename with part number.

    Args:
        input_path: Original input file path
        part_number: Current part number (1-indexed)
        total_parts: Total number of parts

    Returns:
        Output filename (e.g., "document_part1.pdf")
    """
    path = Path(input_path)
    stem = path.stem  # Filename without extension
    return f"{stem}_part{part_number}.pdf"


def split_pdf_by_ranges(
    input_path: str,
    split_points: List[Tuple[int, int]],
    output_dir: str | None = None,
) -> List[str]:
    """
    Split a PDF file according to the given page ranges.

    Args:
        input_path: Path to input PDF file
        split_points: List of (start_page, end_page) tuples (0-indexed, end exclusive)
        output_dir: Output directory (None = same as input file)

    Returns:
        List of output file paths

    Raises:
        Exception: If PDF reading or writing fails
    """
    input_path_obj = Path(input_path)
    reader = PdfReader(input_path)

    # Determine output directory
    if output_dir is None:
        output_dir_path = input_path_obj.parent
    else:
        output_dir_path = Path(output_dir)
        # Create output directory if it doesn't exist
        output_dir_path.mkdir(parents=True, exist_ok=True)

    output_files = []
    total_parts = len(split_points)

    for part_num, (start_page, end_page) in enumerate(split_points, start=1):
        # Create a new PDF writer for this chunk
        writer = PdfWriter()

        # Add pages to this chunk
        for page_num in range(start_page, end_page):
            writer.add_page(reader.pages[page_num])
            # Simple progress indicator
            print(f"Processing page {page_num + 1}/{len(reader.pages)}...", end="\r")

        # Copy metadata from original PDF
        if reader.metadata:
            writer.add_metadata(reader.metadata)

        # Generate output filename
        output_filename = generate_output_filename(
            input_path, part_num, total_parts
        )
        output_path = output_dir_path / output_filename

        # Write the output file
        with open(output_path, "wb") as output_file:
            writer.write(output_file)

        output_files.append(str(output_path))
        print(f"Created: {output_filename} (pages {start_page + 1}-{end_page})")

    return output_files


def split_pdf(
    input_path: str,
    strategy: SplitStrategy,
    strategy_value: int,
    output_dir: str | None = None,
    pdf_info: Dict[str, Any] | None = None,
) -> List[str]:
    """
    Split a PDF file using the specified strategy.

    Args:
        input_path: Path to input PDF file
        strategy: Splitting strategy (MAX_SIZE or MAX_PAGES)
        strategy_value: Value for the strategy (MB for MAX_SIZE, pages for MAX_PAGES)
        output_dir: Output directory (None = same as input file)
        pdf_info: Pre-analyzed PDF information (optional, will analyze if not provided)

    Returns:
        List of output file paths

    Raises:
        ValueError: If strategy is invalid or strategy_value is invalid
        Exception: If PDF processing fails
    """
    # Get PDF info if not provided
    if pdf_info is None:
        from .pdf_analyzer import analyze_pdf

        pdf_info = analyze_pdf(input_path)

    page_count = pdf_info["page_count"]

    # Check if splitting is needed
    if strategy == SplitStrategy.MAX_SIZE:
        file_size_mb = pdf_info["file_size_mb"]
        if file_size_mb <= strategy_value:
            print(
                f"File size ({file_size_mb:.2f}MB) is already below max size ({strategy_value}MB)."
            )
            print("No splitting needed.")
            return [input_path]

    # Calculate split points based on strategy
    if strategy == SplitStrategy.MAX_SIZE:
        print(f"Splitting by max size: {strategy_value}MB")
        split_points = calculate_split_points_by_size(
            input_path, page_count, strategy_value
        )
    elif strategy == SplitStrategy.MAX_PAGES:
        print(f"Splitting by max pages: {strategy_value}")
        split_points = calculate_split_points_by_pages(page_count, strategy_value)
    else:
        raise ValueError(f"Unknown strategy: {strategy}")

    # Check if splitting is needed
    if len(split_points) == 1:
        print("File doesn't need splitting with the given parameters.")
        return [input_path]

    print(f"Will create {len(split_points)} output file(s)")

    # Perform the split
    return split_pdf_by_ranges(input_path, split_points, output_dir)

