# The Open Source Journey

_Communities, Culture, and Contributions_

FreeCampus is developing this book for first-time open source contributors. The
outline includes a preface, 12 chapters, and eight appendices. Chapter text will
follow in later contributions.

## Preview the book

With [Quarto](https://quarto.org/) 1.11.9 installed, run the following command
from the repository root.

```sh
quarto preview docs --to html
```

To build both editions, run `quarto render docs --to all`. Open
`docs/_site/index.html` or `docs/_site/open-source-journey.pdf`.

## Work on the outline

The [preface](docs/index.qmd), [chapters](docs/chapters/), and
[appendices](docs/appendices/) are Quarto Markdown files. Both editions follow
the [same reading order](docs/_quarto.yml). Edit the existing file for each
chapter and let Quarto generate the numbering.

For the full local checks, create the environment with
`conda env create --file conda.yaml`, run `conda activate freecampus-course`,
then run `poetry install` and `poetry run makim all.ci`.

## Publish to GitHub Pages

Set **Settings → Pages → Source** to **GitHub Actions**, then run the
**Documentation** workflow from `main`. To publish automatically on future
pushes to `main`, set the Actions repository variable `PUBLISH_COURSE_SITE` to
`true` after configuring Pages.

## License

The book is licensed under
[Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)](LICENSE).
See the [upstream notices](LICENSES/README.md) for the project infrastructure.
