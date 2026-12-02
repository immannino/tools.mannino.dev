# Scripts

## Python (`python/`)

Use a PEP 723 header so `uv` installs dependencies on the fly:

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""One-line summary used on the index page.

Usage: uv run https://tools.mannino.dev/python/name.py [args]
"""
```

Run locally while developing: `uv run python/name.py`. Run published: `uv run https://tools.mannino.dev/python/name.py`.
Write output to the current directory (like `walls/` in `winter-grain-wallpapers.py`), never next to the script.

## JS / TS (`js/`)

Deno runs TypeScript directly and fetches `https://` or `npm:` imports.

```ts
/**
 * One-line summary used on the index page.
 *
 * Usage: deno run --allow-read https://tools.mannino.dev/js/name.ts
 */
```

Document the permission flags the script needs in the Usage line. Prefer the narrowest flags.
