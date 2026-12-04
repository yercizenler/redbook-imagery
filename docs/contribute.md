# Contribute & make your own Redbook

## Contribute

Every page has an edit button (top right) that opens it on GitHub. Small changes like a new source, event, country note or project are welcome as pull requests.

Run the site locally:

```bash
pip install -r requirements.txt
mkdocs serve
```

## Make your own Redbook

A Redbook is a short, practical, open guide to the resources that matter in a crisis, for a country, a city or a domain (health facilities, water, shelters…). To start one:

1. Fork [this repository](https://github.com/yercizenler/redbook-imagery).
2. Replace the pages in `docs/` with your topic, keeping the structure: *where is it*, *what may I do with it*, *who to work with*, *how to work offline*.
3. Enable GitHub Pages (Settings → Pages → Source: GitHub Actions).
4. Tell us, so we can link to it here.

## Take it offline

Each build produces a self-contained site that works without internet. Download the `site` artifact from the latest [GitHub Actions run](https://github.com/yercizenler/redbook-imagery/actions), unzip it, and open `index.html`, or put it on an offline server such as Internet-in-a-Box or Project NOMAD.
