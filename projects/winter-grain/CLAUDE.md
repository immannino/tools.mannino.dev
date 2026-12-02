# Winter Grain: grainy-gradient Christmas art

Style: "grainy gradient" / grainy blur / aura gradient. Dark base, 6-8 stretched
colour ellipses, low-frequency coordinate warp, blur, then film grain. Type is a
tall high-contrast serif (Instrument Serif, free stand-in), italic line over upright
line, layered white text-shadow glow, four-point sparkles, thin pill outline.
Inspired by a Dribbble pack by barsrsind; all textures here are original.

## Layout
- generator/index.html  Single-file WebGL + canvas generator (fragment shader does
  blobs/warp/grain; 2D canvas draws text). Fonts are base64-embedded. Palettes and
  composition recipes are in the JS (PAL, recipe()). Export sizes in SIZES.
- scripts/wallpapers.py  numpy/PIL renderer: Beacon, Eclipse Ornament, Signal Tree
  at phone 2160x4680, desktop 3840x2160, ultrawide 5120x2160.
- scripts/textures_*.py  numpy poster textures (palettes: polar, cranberry, ...).
- scripts/poster_canvas_build.py  built HTML for the Claude Design canvas (not needed in Code).
- reference/  contact sheets of past output.

## Known issues / next steps
- Generator look is simpler than the hand-tuned Python textures; port the Python
  recipes or add curated per-palette compositions.
- Add Beacon/Eclipse/Tree as selectable scenes in the generator.
- Persist text in the URL hash (currently palette/comp/seed/sliders only).
- Preview font loads from base64; for a Nuxt port make it a component + presets file.
- Untested: real-phone export of 4K sizes. Fall back to 1080 sizes.
Python deps: numpy, scipy, pillow. Test generator with playwright (chromium, swiftshader).
