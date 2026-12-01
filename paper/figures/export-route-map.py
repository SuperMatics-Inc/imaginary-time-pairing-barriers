import argparse
from pathlib import Path

import pymupdf


ROOT = Path(__file__).resolve().parents[2]
PDF = ROOT / "_readable" / "build" / "main.pdf"
OUTPUT = Path(__file__).with_name("route-map.png")
CAPTION = "Scope map."
BOX_HEADINGS = (
    "Question in the pure models",
    "Proved inputs",
    "Specific proof-route barriers",
    "Unresolved step",
    "the linear-scale pairing ceiling is neither proved nor refuted here.",
)
MAX_WIDTH = 1400


def main() -> None:
    parser = argparse.ArgumentParser(description="Export the vector scope map, without the manuscript caption.")
    parser.add_argument("pdf", type=Path, nargs="?", default=PDF, help="Compiled manuscript (default: _readable/build/main.pdf)")
    args = parser.parse_args()

    with pymupdf.open(args.pdf) as document:
        pages = [page for page in document if page.search_for(CAPTION)]
        if len(pages) != 1:
            raise SystemExit(f"Expected one page with {CAPTION!r}; found {len(pages)}")
        page = pages[0]
        filled_paths = [drawing["rect"] for drawing in page.get_drawings() if drawing.get("fill") is not None]
        clip = pymupdf.Rect()
        for heading in BOX_HEADINGS:
            hits = page.search_for(heading)
            frames = [rect for rect in filled_paths if any(rect.contains(hit) for hit in hits)]
            if len(frames) != 1:
                raise SystemExit(f"Expected one vector frame enclosing {heading!r}; found {len(frames)}")
            clip |= frames[0]
        clip += (-3, -3, 3, 3)
        scale = (MAX_WIDTH - 1) / clip.width
        pixmap = page.get_pixmap(matrix=pymupdf.Matrix(scale, scale), clip=clip, alpha=False)
    if pixmap.width > MAX_WIDTH:
        raise SystemExit(f"PNG width {pixmap.width}px exceeds {MAX_WIDTH}px")
    pixmap.save(OUTPUT)
    print(f"Wrote {OUTPUT} ({pixmap.width}x{pixmap.height}px)")


if __name__ == "__main__":
    main()
