"""Merge 4 panels into enclosed 2x2 comic strip with pencil-style borders."""
from pathlib import Path
from PIL import Image, ImageDraw
import random

ASSETS = Path(__file__).parent
OUT = ASSETS / "comic-4panel.png"

PANELS = [
    ASSETS / "c__Users_sol03_AppData_Roaming_Cursor_User_workspaceStorage_empty-window_images_1-65e86c58-ef9d-4379-980a-043036ab0835.png",
    ASSETS / "c__Users_sol03_AppData_Roaming_Cursor_User_workspaceStorage_empty-window_images_2-f4107f21-cd74-438c-9694-d687a6946c53.png",
    ASSETS / "c__Users_sol03_AppData_Roaming_Cursor_User_workspaceStorage_empty-window_images_3-ff3cec6a-6a5e-480b-8cf5-a97a66467147.png",
    ASSETS / "c__Users_sol03_AppData_Roaming_Cursor_User_workspaceStorage_empty-window_images_4-71ae6f1d-8fdd-46cc-9bd8-9a0cb097ada1.png",
]

GUTTER = 14
BORDER_PAD = 6
OUTER_MARGIN = 56  # extra paper around whole comic to highlight panel border edges
TARGET_W = 1024
TARGET_H = 1024


def sample_paper_color(paths: list[Path], margin: int = 40) -> tuple[int, int, int]:
    """Average background from image edges/corners."""
    pixels: list[tuple[int, int, int]] = []
    for path in paths:
        im = Image.open(path).convert("RGB")
        w, h = im.size
        for x in range(w):
            for y in range(min(margin, h)):
                pixels.append(im.getpixel((x, y)))
                pixels.append(im.getpixel((x, h - 1 - y)))
        for y in range(h):
            for x in range(min(margin, w)):
                pixels.append(im.getpixel((x, y)))
                pixels.append(im.getpixel((w - 1 - x, y)))
    return tuple(sum(c[i] for c in pixels) // len(pixels) for i in range(3))


def load_and_fit(path: Path, size: tuple[int, int], paper: tuple[int, int, int]) -> Image.Image:
    img = Image.open(path).convert("RGB")
    img.thumbnail(size, Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", size, paper)
    ox = (size[0] - img.width) // 2
    oy = (size[1] - img.height) // 2
    canvas.paste(img, (ox, oy))
    return canvas


def draw_pencil_stroke(draw, p0, p1, seed: int, color=(72, 70, 66), width=1, wobble=1):
    x0, y0 = p0
    x1, y1 = p1
    length = max(abs(x1 - x0), abs(y1 - y0), 1)
    rng = random.Random(seed)
    for i in range(0, length, 5):
        t0 = i / length
        t1 = min((i + 5) / length, 1.0)
        sx = int(x0 + (x1 - x0) * t0) + rng.randint(-wobble, wobble)
        sy = int(y0 + (y1 - y0) * t0) + rng.randint(-wobble, wobble)
        ex = int(x0 + (x1 - x0) * t1) + rng.randint(-wobble, wobble)
        ey = int(y0 + (y1 - y0) * t1) + rng.randint(-wobble, wobble)
        draw.line([(sx, sy), (ex, ey)], fill=color, width=width)


def draw_pencil_rect(draw, box: tuple[int, int, int, int], seed: int):
    """Closed rectangle border with thin pencil strokes."""
    x0, y0, x1, y1 = box
    main = (68, 66, 62)
    faint = (118, 116, 112)
    draw_pencil_stroke(draw, (x0, y0), (x1, y0), seed=seed, color=main)
    draw_pencil_stroke(draw, (x0, y0 + 1), (x1, y0 + 1), seed=seed + 1, color=faint)
    draw_pencil_stroke(draw, (x1, y0), (x1, y1), seed=seed + 2, color=main)
    draw_pencil_stroke(draw, (x1 + 1, y0), (x1 + 1, y1), seed=seed + 3, color=faint)
    draw_pencil_stroke(draw, (x1, y1), (x0, y1), seed=seed + 4, color=main)
    draw_pencil_stroke(draw, (x1, y1 + 1), (x0, y1 + 1), seed=seed + 5, color=faint)
    draw_pencil_stroke(draw, (x0, y1), (x0, y0), seed=seed + 6, color=main)
    draw_pencil_stroke(draw, (x0 + 1, y1), (x0 + 1, y0), seed=seed + 7, color=faint)


def main():
    paper = sample_paper_color(PANELS)
    panel_size = (TARGET_W, TARGET_H)
    panels = [load_and_fit(p, panel_size, paper) for p in PANELS]

    pw, ph = panel_size
    total_w = pw * 2 + GUTTER
    total_h = ph * 2 + GUTTER
    comic = Image.new("RGB", (total_w, total_h), paper)

    positions = [
        (0, 0),
        (pw + GUTTER, 0),
        (0, ph + GUTTER),
        (pw + GUTTER, ph + GUTTER),
    ]
    for img, (x, y) in zip(panels, positions):
        comic.paste(img, (x, y))

    draw = ImageDraw.Draw(comic)

    # per-panel closed borders only (no center cross)
    cells = [
        (BORDER_PAD, BORDER_PAD, pw - BORDER_PAD, ph - BORDER_PAD),
        (pw + GUTTER + BORDER_PAD, BORDER_PAD, pw + GUTTER + pw - BORDER_PAD, ph - BORDER_PAD),
        (BORDER_PAD, ph + GUTTER + BORDER_PAD, pw - BORDER_PAD, ph + GUTTER + ph - BORDER_PAD),
        (
            pw + GUTTER + BORDER_PAD,
            ph + GUTTER + BORDER_PAD,
            pw + GUTTER + pw - BORDER_PAD,
            ph + GUTTER + ph - BORDER_PAD,
        ),
    ]
    for i, box in enumerate(cells):
        draw_pencil_rect(draw, box, seed=100 + i * 10)

    # expand canvas with matching paper margin outside all panel borders
    final_w = total_w + OUTER_MARGIN * 2
    final_h = total_h + OUTER_MARGIN * 2
    final = Image.new("RGB", (final_w, final_h), paper)
    final.paste(comic, (OUTER_MARGIN, OUTER_MARGIN))

    final.save(OUT, quality=95)
    print(f"Saved: {OUT} ({final_w}x{final_h}) paper={paper}")


if __name__ == "__main__":
    main()
