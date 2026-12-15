# The Open Source Journey

- Follow the [editorial guidelines](EDITORIAL_GUIDELINES.md) when writing or
  reviewing the book.
- Keep front matter in `docs/index.qmd`, one QMD file per chapter in
  `docs/chapters/`, and reference material in `docs/appendices/`.
- Use the single reading order in `docs/_quarto.yml` for HTML and PDF. Update it
  when adding, moving, or renaming a page. Let Quarto number the chapters.
- Write for first-time contributors. Keep program-specific references confined
  to the audience section of the preface. Leave out quizzes and course
  challenges.
- Keep rendered files and caches out of Git.

## Checks

Run `poetry run makim tests.unit` and `poetry run makim docs.build` for book
changes. Use `poetry run makim all.ci` for the full local suite and
`poetry check --lock` after dependency changes.
