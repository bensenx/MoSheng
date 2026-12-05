"""Render the shell icons from the same ink-block mark used inside MoSheng."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter


ASSETS = Path(__file__).resolve().parents[1] / "assets"
INK = "#28252c"
PAPER = "#fff9ed"
SIZES = (16, 20, 24, 28, 32, 40, 48, 64, 96, 128, 256)


def render(mark, size):
    # The pale keyline should still cover most of a pixel in the Windows tray.
    scale = 4
    side = size * scale
    radius = max(3, round(side * 0.012))
    height = side - 2 * (radius + 1)
    width = round(height * mark.width / mark.height)
    ink = Image.new("L", (side, side))
    ink.paste(mark.resize((width, height), Image.Resampling.LANCZOS),
              ((side - width) // 2, (side - height) // 2))

    # Fill the enclosed microphone with paper, keeping the open brush cut and
    # corners transparent so the mark works on both light and dark taskbars.
    exterior = ink.point(lambda a: 255 if a >= 128 else 0)
    ImageDraw.floodfill(exterior, (0, 0), 128)
    silhouette = exterior.point(lambda a: 0 if a == 128 else 255)
    frame = Image.new("RGBA", ink.size, PAPER)
    frame.putalpha(silhouette.filter(ImageFilter.MaxFilter(2 * radius + 1)))
    overlay = Image.new("RGBA", ink.size, INK)
    overlay.putalpha(ink)
    frame.alpha_composite(overlay)
    return frame.resize((size, size), Image.Resampling.LANCZOS)


def main():
    with Image.open(ASSETS / "inkblock.png") as source:
        mark = source.getchannel("A")
    frames = [render(mark, size) for size in SIZES]
    frames[-1].save(ASSETS / "icon.ico", sizes=[frame.size for frame in frames],
                    append_images=frames[:-1])
    render(mark, 512).save(ASSETS / "icon.png")


if __name__ == "__main__":
    main()
