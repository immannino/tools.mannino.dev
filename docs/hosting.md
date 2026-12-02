# Hosting

Static files on GitHub Pages, deployed by `.github/workflows/pages.yml` on every push to `main`. The
workflow runs `build.py check`, regenerates `index.html` and `manifest.json`, and publishes the repo root.
The generated files are also committed, so run `uv run build.py` before pushing to keep them in sync.

## One-time setup

1. Create the GitHub repo (planned name `immannino/tools.mannino.dev`) and push `main`.
2. Repo Settings > Pages > Source: **GitHub Actions**.
3. DNS for `mannino.dev`: add `CNAME  tools  immannino.github.io`.
4. Pages > Custom domain: `tools.mannino.dev` (with Actions deploys the `CNAME` file is ignored; the setting is what counts). Enable "Enforce HTTPS" once the certificate is issued.

## Why runnable scripts work

`uv run <url>` and `deno run <url>` just fetch the file over HTTPS, so any static host works. Files
are served as-is with a permissive CORS header from GitHub Pages. Plain `.py` and `.ts` are served as text.

## Security note

Running a URL runs whatever is at that URL right now. Anything pushed to `main` is live for every
caller. For anything that touches files or credentials, document that in the script's docstring.
