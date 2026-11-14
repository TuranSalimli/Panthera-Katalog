#!/usr/bin/env python3
"""public/images -> public/images/thumbs (kart, 560px) və public/images/view (modal, 1400px) webp.
Yeni şəkil əlavə etdikdən sonra:  python tools/make-thumbs.py
Yalnız dəyişən/yeni şəkilləri emal edir. Orijinallara toxunmur."""
import os, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageOps

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public", "images")
ROOT = os.path.normpath(ROOT)
SIZES = {"thumbs": (560, 72), "view": (1400, 80)}  # (max eni, keyfiyyət)
EXT = {".jpg", ".jpeg", ".png", ".webp"}

def process(name):
    src = os.path.join(ROOT, name)
    done = 0
    for folder, (width, quality) in SIZES.items():
        dst = os.path.join(ROOT, folder, name + ".webp")
        if os.path.exists(dst) and os.path.getsize(dst) > 0 and os.path.getmtime(dst) >= os.path.getmtime(src):
            continue
        with Image.open(src) as im:
            im = ImageOps.exif_transpose(im)
            im = im.convert("RGBA" if im.mode in ("RGBA", "LA", "P") else "RGB")
            if im.width > width:
                im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
            im.save(dst, "WEBP", quality=quality, method=6)
        done += 1
    return name, done

def main():
    for folder in SIZES:
        os.makedirs(os.path.join(ROOT, folder), exist_ok=True)
    files = [f for f in os.listdir(ROOT)
             if os.path.isfile(os.path.join(ROOT, f)) and os.path.splitext(f)[1].lower() in EXT]
    with ThreadPoolExecutor(max_workers=os.cpu_count() or 2) as ex:
        n = 0
        for name, done in ex.map(process, files):
            n += done
    print(f"{len(files)} şəkil yoxlandı, {n} fayl yaradıldı")

if __name__ == "__main__":
    sys.exit(main())
