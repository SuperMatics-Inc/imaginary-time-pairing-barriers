from pathlib import Path

import fitz


ROOT = Path(__file__).resolve().parents[2]
PDF = ROOT / "_readable" / "main.pdf"
OUTPUT = Path(__file__).with_name("route-map.png")
CAPTION = "Scope map of this paper."
MAX_WIDTH = 1400


def main() -> None:
    document = fitz.open(PDF)
    matches = [
        (page, rect)
        for page in document
        for rect in page.search_for(CAPTION)
    ]
    if len(matches) != 1:
        raise SystemExit(f"Expected one figure caption {CAPTION!r}; found {len(matches)}")

    page, caption = matches[0]
    clip = fitz.Rect(
        32,
        max(0, caption.y0 - 265),
        page.rect.width - 32,
        min(page.rect.height, caption.y1 + 10),
    )
    scale = (MAX_WIDTH - 1) / clip.width
    pixmap = page.get_pixmap(
        matrix=fitz.Matrix(scale, scale),
        clip=clip,
        alpha=False,
    )
    pixmap.save(OUTPUT)
    if pixmap.width > MAX_WIDTH:
        raise SystemExit(f"PNG width {pixmap.width}px exceeds {MAX_WIDTH}px")
    print(f"Wrote {OUTPUT} ({pixmap.width}x{pixmap.height}px)")


if __name__ == "__main__":
    main()
