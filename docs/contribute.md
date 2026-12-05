# Contribute & make your own Redbook

## Contribute

Every page has an edit button (top right) that opens it on GitHub. Small changes like a new source, event, country note or project are welcome as pull requests.

For bigger changes, preview the site on your computer first:

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/mkdocs serve          # http://127.0.0.1:8000, reloads on save
```

Before you open the pull request, run the same checks as the automated tests:

```bash
.venv/bin/python tests/check_events.py
.venv/bin/mkdocs build --strict
```

Full contributor guide: the [README on GitHub](https://github.com/yercizenler/redbook-imagery#contributing).

## Make your own Redbook

A Redbook is a short, practical, open guide to the resources that matter in a crisis, for a country, a city or a domain (health facilities, water, shelters…). To start one:

1. Fork [this repository](https://github.com/yercizenler/redbook-imagery).
2. Replace the pages in `docs/` with your topic, keeping the structure: *where is it*, *what may I do with it*, *who to work with*, *how to work offline*.
3. Enable GitHub Pages (Settings → Pages → Source: GitHub Actions).
4. [Open an issue](https://github.com/yercizenler/redbook-imagery/issues) to tell us, so we can link to it here.

## Take it offline

Each build produces a self-contained site that works without internet. Download the `site` artifact from the latest successful [GitHub Actions run](https://github.com/yercizenler/redbook-imagery/actions), unzip it, and open `index.html`, or put it on an offline server such as Internet-in-a-Box or Project NOMAD.

You need a free GitHub account to download it, and GitHub deletes each copy after 90 days. Download it **before** you deploy and keep it with your other offline files.
