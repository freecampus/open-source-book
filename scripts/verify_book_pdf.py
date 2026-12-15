"""Verify that the book PDF opens and contains readable text."""

from __future__ import annotations

from pathlib import Path

from pypdf import PdfReader

PDF = Path("docs/_site/open-source-journey.pdf")


def main() -> None:
    """Check the PDF before publishing."""
    pdf = PdfReader(PDF, strict=True)
    if not pdf.pages or not any(page.extract_text().strip() for page in pdf.pages):
        raise ValueError(f"{PDF} contains no readable text")
    print(f"Verified {PDF} ({len(pdf.pages)} pages)")


if __name__ == "__main__":
    main()
