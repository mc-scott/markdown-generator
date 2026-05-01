# Convert documents to markdown

Uses [MarkItDown](https://github.com/microsoft/markitdown) by Microsoft to extract text from PDFs and convert them to Markdown. Supports converting an entire PDF or a specific page range — handy for targeting a single chapter or section of documentation without processing the whole file.

## Setup

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync
```

Place PDFs in `pdf/`, markdown is saved to `md/`.

## Usage

### Full PDF

```bash
uv run python main.py pdf/book.pdf
# or with a specific destination
uv run python main.py pdf/book.pdf > md/book.md
```

Output: `md/book.md`

### Specific pages

```bash
# Single range
uv run python main.py pdf/book.pdf --pages 5-12

# Multiple ranges and individual pages
uv run python main.py pdf/book.pdf --pages 5-12,20,25-30

# Custom output path
uv run python main.py pdf/book.pdf --pages 5-12 -o md/chapter1.md
```

Page numbers are 1-based (as printed in the document). Output defaults to `md/<stem>_p<pages>.md` (e.g. `md/book_p5-12.md`).
