# Dawn & Dusk post maker

A simple tool for Dawn & Dusk France volunteers to make adoption posts for Instagram and Facebook: add dog photos, pick one of five photo layouts, type the name, facts and a message, and save a PNG (square, tall or story size).

- Web version: https://connorstickler.github.io/Dawn-and-dusk-post-maker/ (the built `index.html` at the root of `main`).
- Android: download `DD-Post-Maker.apk` from the latest release.

The page source is `src/index.html`. `python3 build.py` inlines the fonts (Montserrat for the logo lettering, plus the site fonts Quicksand, Nunito Sans and Amatic SC, all SIL Open Font License) and the logo into `dist/index.html`. Every push to `main` rebuilds the page and the APK.
