# Ideas, not built yet

## Search
Add a search box to the index once the list is long enough to need it (roughly 20+ items).

- Cheapest option: client-side filter over `manifest.json` (already has titles, descriptions, tags, scripts and apps). A few lines of inline JS, no dependencies.
- yearn.css already styles `<form role="search">` as a pill search bar.
- If it outgrows that, build a tiny prebuilt index in `build.py` or use Pagefind.
- Keep tags consistent in `tools.json` now so filtering works well later.
