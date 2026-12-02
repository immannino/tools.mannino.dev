# tools.mannino.dev

Small single-file HTML tools, runnable scripts, and links to bigger projects. Modeled on
[simonw/tools](https://github.com/simonw/tools), styled with [yearn.css](https://yearn.ope.cool).

Live site: https://tools.mannino.dev

## Layout

| Path | What |
|---|---|
| `*.html` | One tool per file, served at `/<slug>.html`. Self-contained; links yearn.css from its CDN. |
| `tools.json` | Registry: HTML tools (title, description, tags, date) and links to external apps. |
| `python/` | Scripts with PEP 723 headers. `uv run https://tools.mannino.dev/python/<file>` |
| `js/` | Deno scripts. `deno run https://tools.mannino.dev/js/<file>` |
| `projects/<slug>/` | Source, notes and reference material behind a tool. Not part of the index. |
| `docs/` | How this repo works. |
| `templates/tool.html` | Starter page for a new tool. |
| `build.py` | Generates `index.html` and `manifest.json`. Stdlib only. |
| `site.css` | A few lines on top of yearn.css. |

`index.html` and `manifest.json` are generated. Never edit them by hand.

## Add a tool

```sh
uv run build.py new my-tool "My Tool"   # scaffolds my-tool.html, registers it in tools.json
# build the tool in my-tool.html, set its real description in tools.json
uv run build.py                         # regenerate index.html + manifest.json
uv run build.py check                   # fails on unregistered files or TODO descriptions
```

## Add a script

Drop a file in `python/` (start from `python/hello.py`) or `js/` (from `js/hello.ts`). Put a one-line
summary first in the docstring or `/** */` comment, because that line becomes the index description.
Then run `uv run build.py`.

## Add a link to a bigger app

Add an entry under `apps` in `tools.json`, then rebuild.

## Deploy

GitHub Actions deploys to GitHub Pages on every push to `main` (`.github/workflows/pages.yml`).
See `docs/hosting.md` for the DNS and Pages setup.

More: `docs/scripts.md`, `docs/conventions.md`.
