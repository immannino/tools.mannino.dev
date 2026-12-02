# Conventions

- **Slugs**: lowercase, dashes. The slug is the file name and URL.
- **One file per tool**: HTML, CSS and JS inline, so a tool still works if downloaded alone. Heavy
  assets (fonts) may be base64-embedded, as in `winter-grain.html`.
- **Styling**: new tool pages link `https://yearn.ope.cool/yearn.css` (see `templates/tool.html`).
  A tool with its own look (like the dark editor UI of Winter Grain) may skip yearn.
- **Descriptions**: one or two plain sentences saying what it does. They show on the index and in
  `manifest.json`.
- **Supporting material** (Python renderers, reference images, design notes) goes in
  `projects/<slug>/`, not at the root.
- **No secrets**, ever. This repo is public.
- **Generated files** (`index.html`, `manifest.json`) are committed; regenerate rather than edit.
