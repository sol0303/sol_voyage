"""Overlay official Dexmal logo onto robot forearm (小臂)."""
from pathlib import Path
from PIL import Image, ImageOps

ASSETS = Path(__file__).parent
PANEL = ASSETS / "c__Users_sol03_AppData_Roaming_Cursor_User_workspaceStorage_empty-window_images_4-38dbcfbe-be27-4978-b152-1c555f7bf5f8.png"
LOGO_REF = ASSETS / "dexmal-logo-ref.png"
OUT = ASSETS / "panel4-dexmal-logo-v2.png"

# Official header wordmark: X icon + DEXMAL
LOGO_BOX = (18, 32, 310, 92)


def white_to_alpha(img: Image.Image) -> Image.Image:
    img = img.convert("RGBA")
    px = img.load()
    for y in range(img.height):
        for x in range(img.width):
            r, g, b, a = px[x, y]
            if r > 235 and g > 235 and b > 235:
                px[x, y] = (r, g, b, 0)
    return img


def main():
    base = Image.open(PANEL).convert("RGBA")
    ref = Image.open(LOGO_REF)
    logo = white_to_alpha(ref.crop(LOGO_BOX))

    # small logo for forearm
    target_w = int(base.width * 0.105)
    logo = ImageOps.contain(logo, (target_w, int(target_w * 0.30)), Image.Resampling.LANCZOS)
    # align with forearm angle (elbow -> wrist, viewer-left arm)
    logo = logo.rotate(18, expand=True, resample=Image.Resampling.BICUBIC)

    # forearm center: between elbow and wrist on left arm
    x = int(base.width * 0.31) - logo.width // 2
    y = int(base.height * 0.645) - logo.height // 2
    base.paste(logo, (x, y), logo)
    base.convert("RGB").save(OUT, quality=95)
    print(f"Saved {OUT} at ({x},{y}) size {logo.size}")


if __name__ == "__main__":
    main()
