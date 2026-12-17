# The Open Source Journey

_Communities, Culture, and Contributions_

FreeCampus is developing this book for first-time open source contributors. The
[preface](docs/index.qmd),
[chapter 1](docs/chapters/01-discovering-open-source.qmd),
[chapter 2](docs/chapters/02-finding-your-place.qmd),
[chapter 3](docs/chapters/03-the-human-side.qmd),
[chapter 4](docs/chapters/04-communication-and-collaboration.qmd),
[chapter 5](docs/chapters/05-tools-and-workflows.qmd),
[chapter 12](docs/chapters/12-best-practices.qmd), and the first
[recommended readings](docs/appendices/recommended-reading.qmd) are ready to
read. Chapters 6–11, chapter 13, and the other appendices are outlines.

Choose **Install app** on the book’s home page or in a page footer to open the
book from your home screen. The app uses the internet. Choose **Download PDF**
for offline reading.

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
the [same reading order](docs/_quarto.yml). Start each chapter filename with its
two-digit position and a dash, as in `01-discovering-open-source.qmd`. Quarto
numbers the headings automatically.

For the full local checks, create the environment with
`conda env create --file conda.yaml`, run `conda activate freecampus-course`,
then run `poetry install` and `poetry run makim all.ci`.

## Preview pull requests on Netlify

Open the **Deploy Preview** check on a pull request to read the proposed changes
online. The same preview URL updates after each successful build. The preview
includes the PDF generated from that revision.

For initial setup, connect `freecampus/open-source-book` to Netlify, use `main`
as the production branch, and enable Deploy Previews for pull requests. Leave
the base directory at the repository root. [netlify.toml](netlify.toml) installs
Quarto and Poetry, runs the same `makim docs.build` task as CI, and publishes
`docs/_site/`. Fork previews may need approval under the project's
[untrusted deploys policy](https://docs.netlify.com/deploy/deploy-overview/#untrusted-deploys-policy).

## Publish to GitHub Pages

The **Documentation** workflow builds the site and PDF on every pull request.
Only pushes to `main` and manual runs on `main` publish the contents of
`docs/_site/` to `gh-pages`.

1. Wait for the first successful **Documentation** run on `main` to create
   `gh-pages`. You can also start it from **Actions → Documentation → Run
   workflow**.
2. In **Settings → Pages → Build and deployment**, choose **Deploy from a
   branch**.
3. Select `gh-pages` and `/ (root)`, then click **Save**.

Edit sources on `main` through pull requests. Each deployment replaces the
generated branch and its history.

## License

The book is licensed under
[Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)](LICENSE).
See the [upstream notices](LICENSES/README.md) for the project infrastructure.
