# Build the manuscript

Use Tectonic 0.17.0. The inputs are `paper/main.tex`, `paper/refs.bib`, and the two TikZ sources under `paper/figures/`, together with Tectonic's TeX bundle. The README PNG and checked-in PDF are outputs, not build inputs.

The pinned `paper/main.pdf` has 21 pages and 224,401 bytes. Its SHA-256 is `03e051da0d86deb509aad6848dbfde3d18566b2f24f107bf66e1fa62685f1fe3`.

From the repository root, build into a separate directory so the checked-in PDF remains available for comparison:

```sh
mkdir -p _readable/build
SOURCE_DATE_EPOCH=1795132800 tectonic -X compile paper/main.tex -Z deterministic-mode --keep-logs --outdir _readable/build
cmp paper/main.pdf _readable/build/main.pdf
```

The same epoch and deterministic mode are pinned in CI. The Windows build uses `D:/dev/tools/tectonic/tectonic.exe` in place of `tectonic`.

To verify from tracked files only, extract `git archive HEAD` to a fresh directory, run the commands above there, then run `sha256sum -c MANIFEST.sha256` from the archive root with GNU coreutils. This checks raw bytes for every tracked file other than the manifest itself. The byte comparison is verified with the same Tectonic executable and TeX bundle for both builds; it does not imply cross-platform byte identity.

With PyMuPDF installed, run `python paper/figures/export-route-map.py` after the local build above. The exporter defaults to `_readable/build/main.pdf`; pass `paper/main.pdf` or another compiled PDF to use that file instead. It clips to the complete vector diagram, not the manuscript caption, and writes `paper/figures/route-map.png`.
