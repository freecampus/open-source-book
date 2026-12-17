from pathlib import Path

import yaml

DOCS = Path(__file__).resolve().parents[1] / "docs"


def test_book_reading_order() -> None:
    config = yaml.safe_load((DOCS / "_quarto.yml").read_text(encoding="utf-8"))
    book = config["book"]
    preface, *chapters = book["chapters"]
    assert preface == "index.qmd"
    assert len(chapters) == 13
    for number, chapter in enumerate(chapters, start=1):
        assert chapter.startswith(f"chapters/{number:02d}-"), chapter

    for directory, entries in [
        ("chapters", chapters),
        ("appendices", book["appendices"]),
    ]:
        sources = (DOCS / directory).glob("*.qmd")
        assert sorted(entries) == sorted(
            p.relative_to(DOCS).as_posix() for p in sources
        )

    for path in [preface, *chapters, *book["appendices"]]:
        source = (DOCS / path).read_text(encoding="utf-8")
        assert source.startswith("# "), f"{path} needs a book heading"
