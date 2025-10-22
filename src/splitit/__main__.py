"""
Splitit - CLI utility for splitting large PDF files.

Main entry point for the command-line interface.
"""
import argparse
import sys
from pathlib import Path

from .pdf_analyzer import analyze_pdf
from .splitter import split_pdf, SplitStrategy


def create_parser() -> argparse.ArgumentParser:
    """Create and configure the argument parser."""
    parser = argparse.ArgumentParser(
        prog="splitit",
        description="Split large PDF files into smaller chunks",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Split by max size (default: 50MB)
  splitit large_document.pdf
  
  # Split with custom max size
  splitit document.pdf --max-size 25
  
  # Split by max pages per file
  splitit document.pdf --max-pages 50
  
  # Specify output directory
  splitit document.pdf --max-size 30 -o ./output
        """,
    )

    parser.add_argument(
        "input_file",
        type=str,
        help="Path to the input PDF file",
    )

    # Split strategy group (mutually exclusive)
    strategy_group = parser.add_mutually_exclusive_group()
    strategy_group.add_argument(
        "-s",
        "--max-size",
        type=int,
        metavar="MB",
        help="Maximum output file size in megabytes (default: 50)",
    )
    strategy_group.add_argument(
        "-p",
        "--max-pages",
        type=int,
        metavar="N",
        help="Maximum pages per output file",
    )

    # Output options
    parser.add_argument(
        "-o",
        "--output-dir",
        type=str,
        metavar="DIR",
        help="Output directory (default: same as input file)",
    )

    return parser


def validate_args(args: argparse.Namespace) -> None:
    """Validate command-line arguments."""
    # Check input file exists
    input_path = Path(args.input_file)
    if not input_path.exists():
        print(f"Error: File not found: {args.input_file}", file=sys.stderr)
        sys.exit(1)

    if not input_path.is_file():
        print(f"Error: Not a file: {args.input_file}", file=sys.stderr)
        sys.exit(1)

    # Validate max-size value
    if args.max_size is not None and args.max_size <= 0:
        print("Error: --max-size must be a positive number", file=sys.stderr)
        sys.exit(1)

    # Validate max-pages value
    if args.max_pages is not None and args.max_pages <= 0:
        print("Error: --max-pages must be a positive number", file=sys.stderr)
        sys.exit(1)


def main() -> None:
    """Main entry point for the CLI."""
    parser = create_parser()
    args = parser.parse_args()

    # Validate arguments
    validate_args(args)

    # Set default max-size if no strategy specified
    if args.max_size is None and args.max_pages is None:
        args.max_size = 50
        print("Using default: --max-size 50MB")

    # Determine split strategy
    if args.max_size is not None:
        strategy = SplitStrategy.MAX_SIZE
        strategy_value = args.max_size
    else:
        strategy = SplitStrategy.MAX_PAGES
        strategy_value = args.max_pages

    try:
        # Analyze the PDF
        print(f"Analyzing PDF: {args.input_file}")
        pdf_info = analyze_pdf(args.input_file)
        print(f"Total pages: {pdf_info['page_count']}")
        print(f"File size: {pdf_info['file_size_mb']:.2f} MB")

        # Split the PDF
        output_files = split_pdf(
            input_path=args.input_file,
            strategy=strategy,
            strategy_value=strategy_value,
            output_dir=args.output_dir,
            pdf_info=pdf_info,
        )

        # Report success
        print(f"\n✓ Successfully created {len(output_files)} file(s):")
        for output_file in output_files:
            print(f"  - {output_file}")

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

