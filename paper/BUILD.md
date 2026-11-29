# Manuscript build

With AMS-LaTeX and latexmk installed, run `latexmk -pdf -halt-on-error main.tex` in this directory. Use the cached resource bundle with Tectonic for the receipt's local replay.

```sh
SOURCE_DATE_EPOCH=1795910400 tectonic -X compile --only-cached --bundle "$TEX_BUNDLE" main.tex
```

The published inputs in this directory are the TeX and BibTeX sources. Different TeX engines and bundles can generate different PDF bytes.
