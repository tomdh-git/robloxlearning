# Draft. Adds one shared sticker treatment to every raw icon render (transparent PNG):
# thick rounded dark-navy outline + a soft drop shadow, then trims to a centred 512x512 canvas.
# python outline_icons.py <raw_dir> <out_dir>
import sys, os
from PIL import Image, ImageFilter, ImageChops

RAW, OUT = sys.argv[1], sys.argv[2]
NAVY = (18, 26, 54, 255)
SIZE = 512
OUTLINE = 14   # px at 512
os.makedirs(OUT, exist_ok=True)

def sticker(im):
    im = im.convert("RGBA")
    bbox = im.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox()
    im = im.crop(bbox)
    # fit inside the canvas leaving room for outline + shadow
    room = SIZE - 2 * (OUTLINE + 18)
    s = room / max(im.size)
    im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    canvas = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    ox, oy = (SIZE - im.width) // 2, (SIZE - im.height) // 2 - 6
    layer = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0)); layer.paste(im, (ox, oy))
    a = layer.getchannel("A").point(lambda v: 255 if v > 40 else 0)
    # rounded dilation: blur then threshold gives round joins
    grown = a.filter(ImageFilter.GaussianBlur(OUTLINE * 0.6)).point(lambda v: 255 if v > 18 else 0)
    grown = ImageChops.lighter(grown, a.filter(ImageFilter.MaxFilter(2 * (OUTLINE // 2) + 1)))
    grown = grown.filter(ImageFilter.GaussianBlur(1.2))
    shadow = Image.new("RGBA", (SIZE, SIZE), (8, 12, 30, 0))
    sh_a = grown.filter(ImageFilter.GaussianBlur(6)).point(lambda v: int(v * 0.45))
    shadow.putalpha(ImageChops.offset(sh_a, 0, 12))
    outline = Image.new("RGBA", (SIZE, SIZE), NAVY); outline.putalpha(grown)
    out = Image.alpha_composite(canvas, shadow)
    out = Image.alpha_composite(out, outline)
    out = Image.alpha_composite(out, layer)
    return out

names = sorted(f for f in os.listdir(RAW) if f.endswith(".png"))
for f in names:
    sticker(Image.open(os.path.join(RAW, f))).save(os.path.join(OUT, f))
    print("ok", f)

# contact sheet for review
cols = 4; cell = 200
rows = (len(names) + cols - 1) // cols
sheet = Image.new("RGBA", (cols * cell, rows * cell), (60, 90, 140, 255))
for i, f in enumerate(names):
    im = Image.open(os.path.join(OUT, f)).resize((cell, cell), Image.LANCZOS)
    sheet.alpha_composite(im, ((i % cols) * cell, (i // cols) * cell))
sheet.convert("RGB").save(os.path.join(os.path.dirname(OUT.rstrip("/\\")), "icons_contact_sheet.jpg"), quality=90)
