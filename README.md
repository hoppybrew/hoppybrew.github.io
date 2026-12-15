# HoppyBrew website

The one-page website for [HoppyBrew](https://github.com/hoppybrew/hoppybrew),
published with GitHub Pages at <https://hoppybrew.github.io/>.

- `index.html`: the page
- `assets/style.css`: all styling (no web fonts, no external requests)
- `images/`: logo, icons and screenshots (copied from the app repo's
  `documents/images/screenshots/`)
- `.nojekyll`: tells GitHub Pages to serve the files as they are

Preview locally:

```sh
python3 -m http.server 8000
# then open http://localhost:8000/
```
