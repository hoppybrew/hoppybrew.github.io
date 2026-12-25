# HoppyBrew website

The one-page website for [HoppyBrew](https://github.com/hoppybrew/hoppybrew),
published with GitHub Pages at <https://hoppybrew.github.io/>.

- `index.html`: the page
- `assets/style.css`: all styling (no web fonts, no external requests)
- `images/`: logo, brand SVGs and screenshots (from the app repo's
  `documents/images/`)
- `video/walkthrough.mp4`: the 40-second film, made from the app's demo data
- `.nojekyll`: tells GitHub Pages to serve the files as they are

Brand assets come from the app repo's `documents/images/brand/`:
`icon.svg`, `wordmark.svg`, `emblem.svg` and variants. The logo is
`logo.png` (the hop mug on dark green).

Preview locally:

```sh
python3 -m http.server 8000
# then open http://localhost:8000/
```
