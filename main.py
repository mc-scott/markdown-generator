import argparse
import sys
import tempfile
from pathlib import Path

from markitdown import MarkItDown
from pypdf import PdfReader, PdfWriter


def parse_pages(pages_str: str, total_pages: int) -> list[int]:
    indices = set()
    for part in pages_str.split(","):
        part = part.strip()
        if "-" in part:
            start, end = part.split("-", 1)
            indices.update(range(int(start) - 1, int(end)))
        else:
            indices.add(int(part) - 1)

    invalid = [i + 1 for i in indices if i < 0 or i >= total_pages]
    if invalid:
        print(f"Error: page(s) {invalid} out of range (PDF has {total_pages} pages)", file=sys.stderr)
        sys.exit(1)

    return sorted(indices)


def default_output(input_path: Path, pages_str: str) -> Path:
    safe = pages_str.replace(",", "_").replace(" ", "")
    return Path("md") / f"{input_path.stem}_p{safe}.md"


def main():
    parser = argparse.ArgumentParser(description="Convert a PDF (or part of one) to Markdown.")
    parser.add_argument("input", type=Path, help="Path to the source PDF")
    parser.add_argument("--pages", help="Page range(s) to extract, e.g. 5-12 or 5-12,20,25-30")
    parser.add_argument("--output", "-o", type=Path, help="Output .md file (default: md/<stem>_p<pages>.md)")
    args = parser.parse_args()

    if not args.input.exists():
        print(f"Error: '{args.input}' not found", file=sys.stderr)
        sys.exit(1)

    reader = PdfReader(args.input)
    total = len(reader.pages)

    if args.pages:
        indices = parse_pages(args.pages, total)
        output = args.output or default_output(args.input, args.pages)

        writer = PdfWriter()
        for i in indices:
            writer.add_page(reader.pages[i])

        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tmp:
            tmp_path = Path(tmp.name)
            writer.write(tmp)

        try:
            result = MarkItDown().convert(str(tmp_path))
        finally:
            tmp_path.unlink(missing_ok=True)
    else:
        output = args.output or Path("md") / f"{args.input.stem}.md"
        result = MarkItDown().convert(str(args.input))

    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(result.text_content, encoding="utf-8")
    print(f"Written to {output}")


if __name__ == "__main__":
    main()
