# Red Book for Free Imagery <a href='https://yercizenler.org'><img src='https://yercizenler.org/wp-content/uploads/2018/09/yer-cizenlerlogo.png' align="right" height="139" /></a>

A field guide to crisis imagery: who has it, what you may do with it, who to work with, and how to keep working when the internet is gone.

### 📖 Read it at **[yercizenler.github.io/redbook-imagery](https://yercizenler.github.io/redbook-imagery/)**

This repository is the source of that site. This README is about **helping build it**.

> [!CAUTION]
> **Not legal advice. Not even close.** Nothing in this repository or on the site is legally binding. It is general information compiled by volunteers with maps, not lawyers with invoices, and it may be wrong, incomplete or out of date. Licenses and open data programs change without notice: always verify every license and permission with the data provider, and ask a qualified lawyer for your case.
>
> **Please do not sue Batu**, or anyone else at Yer Çizenler or among the contributors, for whatever you do with this information or whatever you get out of it. Full text: [Disclaimer](https://yercizenler.github.io/redbook-imagery/disclaimer.html).

## Contributing

> [!TIP]
> Want to help *map* a crisis rather than edit this guide? Join the [Humanitarian OpenStreetMap Team](https://www.hotosm.org/): [Slack](https://slack.hotosm.org/), [Tasking Manager](https://tasks.hotosm.org/), and our [Collaborate with HOT](https://yercizenler.github.io/redbook-imagery/collaborate.html) page.

Corrections and additions are very welcome, especially from people who have worked through a response. You don't need to know MkDocs: every page is a plain Markdown file in [`docs/`](docs/).

### Quick edit (no setup)

1. Open the page on the site and click the ✏️ edit icon at the top right, or open the file in [`docs/`](docs/) on GitHub.
2. Edit in the browser and choose **Propose changes**.
3. Open the pull request. A maintainer reviews and merges it, and the site updates by itself.

### What we're looking for

| You want to… | Edit | Tips |
|---|---|---|
| Add or correct an imagery source | [`docs/imagery.md`](docs/imagery.md) | Add a row to the table **and** a short section. Link the license text itself. |
| Report a disaster with open imagery | [`docs/events.md`](docs/events.md) | Only once HOT has activated. Follow the pull request guide at the bottom of the page. |
| Share country experience | [`docs/countries.md`](docs/countries.md) | Who publishes imagery, under which license, who to contact. |
| Add an organization | [`docs/organizations.md`](docs/organizations.md) | What they do and *how to plug in during a response*. |
| Add an offline tool or kit | [`docs/offline.md`](docs/offline.md) | Say what hardware it needs and whether it worked for you in the field. |
| Highlight a project | [`docs/projects.md`](docs/projects.md) | Open projects that help in crises. |
| Fix a licensing summary | [`docs/licensing.md`](docs/licensing.md) | Link the provider's license or written permission. |

You can also [open an issue](https://github.com/yercizenler/redbook-imagery/issues) if you'd rather not edit yourself.

### Writing guidelines

- **Link the primary source.** Licenses, program pages and announcements beat blog posts and summaries.
- **Say when you checked.** Programs change fast. Add a month and year to claims that can go stale, e.g. "(checked Dec 2026)".
- **Describe, don't promise.** Write "Vantor releases event imagery under CC BY-NC 4.0", not "you can use Vantor imagery". The site must never read like permission or legal advice.
- **Keep it short and practical.** Someone reading this during a disaster needs *where*, *what license* and *who to contact*.
- **Respect copyright.** Short quotes with attribution only; don't paste whole articles. Only add images or logos you are allowed to redistribute.
- **Protect people.** Don't add data or imagery that could expose vulnerable people. Follow the [humanitarian data principles](https://www.hotosm.org/data-principles/).
- **Plain English.** Many readers use English as a second language. Translations are welcome; open an issue to coordinate.

### Run the site locally

For bigger changes, preview before you open a pull request:

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/mkdocs serve          # http://127.0.0.1:8000, reloads on save
```

Check that it builds without warnings, the same way CI does:

```bash
.venv/bin/mkdocs build --strict
```

### Project structure

```
docs/                 Site content, one Markdown file per page
docs/assets/hot.css   Colors and fonts from the HOT design system (hotosm/ui)
docs/assets/fonts/    Archivo and Barlow, OFL-licensed, served locally for offline use
overrides/main.html   Disclaimer banner, end-of-page notice, GitHub rate-limit warning
mkdocs.yml            Site settings and navigation (add new pages to `nav`)
.github/workflows/    Builds the site, deploys to GitHub Pages, uploads an offline copy
```

GitHub allows 60 anonymous API requests per hour per network, and the theme uses them to show repository details. When a reader's network runs out, a warning appears under the page title pointing them to the repository. The check itself doesn't count against the limit, and it is skipped in the offline copy.

Every push to `main` rebuilds and deploys the site. Each run also uploads the whole site as a `site` artifact under [Actions](https://github.com/yercizenler/redbook-imagery/actions): unzip it and open `index.html` to use it without internet. Downloading needs a GitHub login, and artifacts expire after 90 days.

### Adding a new page

1. Create `docs/your-page.md`.
2. Add it to `nav:` in [`mkdocs.yml`](mkdocs.yml).
3. Run `mkdocs build --strict` to catch broken links.

The disclaimer banner and the end-of-page notice are added automatically. Please don't remove them.

## Make your own Redbook

A Redbook is a short, practical, open guide to the resources that matter in a crisis, for a country, a city or a domain such as health facilities, water or shelter. Fork this repository, replace the pages in `docs/`, enable GitHub Pages (Settings → Pages → Source: GitHub Actions), and [tell us](https://github.com/yercizenler/redbook-imagery/issues) so we can link to it.

## License

The content of this repository and site is licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). You may share and adapt it, also commercially, as long as you give credit, for example: *"Redbook Imagery by Yer Çizenler and contributors, CC BY 4.0"*.

By contributing, you agree that your contribution is published under the same license.

Exceptions: the fonts in `docs/assets/fonts/` are under the SIL Open Font License (see the `*-OFL.txt` files there). Quotes, names and logos of other organizations remain with their owners.

## Maintainers

[Yer Çizenler](https://yercizenler.org), a Turkish OpenStreetMap community. Get in touch through the website or an issue.
