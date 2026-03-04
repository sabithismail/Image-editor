#!/usr/bin/env python3


import os
from datetime import datetime

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    print("\n  Missing package! Run:")
    print("  pip install Pillow\n")
    exit(1)

# ── CONFIG ────────────────────────────────────────────────────────────────────
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "edited_images")
os.makedirs(OUTPUT_DIR, exist_ok=True)

SUPPORTED = {".jpg", ".jpeg", ".png", ".bmp", ".gif", ".webp", ".tiff"}
SEP  = "=" * 60
LINE = "-" * 60

# ── HELPERS ───────────────────────────────────────────────────────────────────
def get_images(folder):
    """Get all image files from a folder."""
    folder = os.path.expanduser(folder.strip('"'))
    if not os.path.isdir(folder):
        return [], f"Folder not found: {folder}"
    images = [
        os.path.join(folder, f) for f in os.listdir(folder)
        if os.path.splitext(f)[1].lower() in SUPPORTED
    ]
    return images, None

def out_path(src, suffix="", ext=None):
    """Build output path in OUTPUT_DIR."""
    name, old_ext = os.path.splitext(os.path.basename(src))
    new_ext = ext or old_ext
    return os.path.join(OUTPUT_DIR, f"{name}{suffix}{new_ext}")

# ── DISPLAY ───────────────────────────────────────────────────────────────────
def print_banner():
    print()
    print(SEP)
    print("        🖼️   BATCH IMAGE EDITOR  🖼️")
    print("  Resize · Convert · Compress · Grayscale · Rotate")
    print(SEP)
    print()

def print_help():
    print("  COMMANDS:")
    print("  folder <path>       -> Set working folder")
    print("  info                -> Show all images in folder")
    print("  resize <w> <h>      -> Resize all images  e.g. resize 800 600")
    print("  convert <fmt>       -> Convert format     e.g. convert png")
    print("  compress <q>        -> Compress JPEGs     e.g. compress 75")
    print("  grayscale           -> Convert to grayscale")
    print("  rotate <deg>        -> Rotate images      e.g. rotate 90")
    print("  watermark <text>    -> Add text watermark e.g. watermark Sabith")
    print("  thumbnail           -> Create 128x128 thumbnails")
    print("  single <file>       -> Process one image only")
    print("  help                -> Show this menu")
    print("  quit                -> Exit")
    print()

def show_info(images):
    if not images:
        print("\n  No images found in this folder.\n")
        return
    print(f"\n  Found {len(images)} image(s):\n")
    print(f"  {'#':<4} {'Filename':<30} {'Size':<12} Dimensions")
    print(LINE)
    for i, path in enumerate(images, 1):
        size_kb = os.path.getsize(path) / 1024
        try:
            with Image.open(path) as img:
                dims = f"{img.width}x{img.height}"
        except Exception:
            dims = "unknown"
        print(f"  {i:<4} {os.path.basename(path):<30} {size_kb:.1f} KB     {dims}")
    print(LINE)
    print()

# ── OPERATIONS ────────────────────────────────────────────────────────────────
def batch_resize(images, width, height):
    print(f"\n  Resizing {len(images)} image(s) to {width}x{height}...")
    ok = 0
    for path in images:
        try:
            with Image.open(path) as img:
                resized = img.resize((width, height), Image.LANCZOS)
                resized.save(out_path(path, "_resized"))
                ok += 1
        except Exception as e:
            print(f"  Error: {os.path.basename(path)}: {e}")
    print(f"  Done! {ok} image(s) saved to {OUTPUT_DIR}\n")

def batch_convert(images, fmt):
    fmt = fmt.lower().strip(".")
    print(f"\n  Converting {len(images)} image(s) to .{fmt}...")
    ok = 0
    for path in images:
        try:
            with Image.open(path) as img:
                # convert RGBA to RGB for JPEG
                out = img.convert("RGB") if fmt in ("jpg","jpeg") and img.mode == "RGBA" else img
                out.save(out_path(path, "_converted", f".{fmt}"))
                ok += 1
        except Exception as e:
            print(f"  Error: {os.path.basename(path)}: {e}")
    print(f"  Done! {ok} image(s) saved to {OUTPUT_DIR}\n")

def batch_compress(images, quality=75):
    quality = max(1, min(95, quality))
    print(f"\n  Compressing {len(images)} image(s) at quality {quality}...")
    ok = 0
    for path in images:
        if os.path.splitext(path)[1].lower() not in (".jpg", ".jpeg"):
            continue
        try:
            with Image.open(path) as img:
                img.save(out_path(path, "_compressed"), quality=quality, optimize=True)
                ok += 1
        except Exception as e:
            print(f"  Error: {os.path.basename(path)}: {e}")
    print(f"  Done! {ok} JPEG(s) compressed and saved to {OUTPUT_DIR}\n")

def batch_grayscale(images):
    print(f"\n  Converting {len(images)} image(s) to grayscale...")
    ok = 0
    for path in images:
        try:
            with Image.open(path) as img:
                img.convert("L").save(out_path(path, "_gray"))
                ok += 1
        except Exception as e:
            print(f"  Error: {os.path.basename(path)}: {e}")
    print(f"  Done! {ok} image(s) saved to {OUTPUT_DIR}\n")

def batch_rotate(images, degrees):
    print(f"\n  Rotating {len(images)} image(s) by {degrees}°...")
    ok = 0
    for path in images:
        try:
            with Image.open(path) as img:
                img.rotate(-degrees, expand=True).save(out_path(path, f"_rot{degrees}"))
                ok += 1
        except Exception as e:
            print(f"  Error: {os.path.basename(path)}: {e}")
    print(f"  Done! {ok} image(s) saved to {OUTPUT_DIR}\n")

def batch_watermark(images, text):
    print(f"\n  Adding watermark '{text}' to {len(images)} image(s)...")
    ok = 0
    for path in images:
        try:
            with Image.open(path).convert("RGBA") as img:
                overlay = Image.new("RGBA", img.size, (255,255,255,0))
                draw    = ImageDraw.Draw(overlay)
                # position: bottom-right
                font_size = max(20, img.width // 20)
                try:
                    font = ImageFont.truetype("arial.ttf", font_size)
                except Exception:
                    font = ImageFont.load_default()
                bbox = draw.textbbox((0,0), text, font=font)
                tw, th = bbox[2]-bbox[0], bbox[3]-bbox[1]
                x = img.width  - tw - 10
                y = img.height - th - 10
                draw.text((x+2, y+2), text, fill=(0,0,0,100), font=font)
                draw.text((x, y),     text, fill=(255,255,255,180), font=font)
                combined = Image.alpha_composite(img, overlay)
                combined.convert("RGB").save(out_path(path, "_wm"))
                ok += 1
        except Exception as e:
            print(f"  Error: {os.path.basename(path)}: {e}")
    print(f"  Done! {ok} image(s) saved to {OUTPUT_DIR}\n")

def batch_thumbnail(images, size=128):
    print(f"\n  Creating {size}x{size} thumbnails for {len(images)} image(s)...")
    ok = 0
    for path in images:
        try:
            with Image.open(path) as img:
                img.thumbnail((size, size), Image.LANCZOS)
                img.save(out_path(path, f"_thumb{size}"))
                ok += 1
        except Exception as e:
            print(f"  Error: {os.path.basename(path)}: {e}")
    print(f"  Done! {ok} thumbnail(s) saved to {OUTPUT_DIR}\n")

# ── MAIN LOOP ─────────────────────────────────────────────────────────────────
def main():
    print_banner()
    print_help()

    images = []
    folder = ""

    while True:
        try:
            raw = input("imgbatch> ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n  Goodbye! 🖼️\n"); break

        if not raw: continue
        parts = raw.split(None, 1)
        cmd   = parts[0].lower()
        arg   = parts[1].strip() if len(parts) > 1 else ""

        if cmd in ("quit", "exit", "q"):
            print("\n  Goodbye! 🖼️\n"); break

        elif cmd == "help": print_help()

        elif cmd == "folder":
            path = arg or input("  Folder path: ").strip()
            imgs, err = get_images(path)
            if err: print(f"\n  Error: {err}\n")
            else:
                images, folder = imgs, path
                print(f"\n  Found {len(images)} image(s) in folder.\n")
                print("  Type 'info' to see them or start editing!\n")

        elif cmd == "single":
            path = arg or input("  Image file path: ").strip()
            path = os.path.expanduser(path.strip('"'))
            if os.path.isfile(path):
                images = [path]
                print(f"\n  Single image loaded: {os.path.basename(path)}\n")
            else:
                print(f"\n  File not found: {path}\n")

        elif cmd == "info":
            show_info(images)

        elif cmd == "resize":
            if not images: print("\n  No images loaded. Use 'folder' first.\n")
            else:
                dims = arg.split()
                if len(dims) < 2 or not dims[0].isdigit() or not dims[1].isdigit():
                    print("\n  Usage: resize <width> <height>   e.g. resize 800 600\n")
                else:
                    batch_resize(images, int(dims[0]), int(dims[1]))

        elif cmd == "convert":
            if not images: print("\n  No images loaded.\n")
            elif not arg: print("\n  Usage: convert <format>   e.g. convert png\n")
            else: batch_convert(images, arg)

        elif cmd == "compress":
            if not images: print("\n  No images loaded.\n")
            else:
                q = int(arg) if arg.isdigit() else 75
                batch_compress(images, q)

        elif cmd == "grayscale":
            if not images: print("\n  No images loaded.\n")
            else: batch_grayscale(images)

        elif cmd == "rotate":
            if not images: print("\n  No images loaded.\n")
            elif not arg.lstrip("-").isdigit():
                print("\n  Usage: rotate <degrees>   e.g. rotate 90\n")
            else: batch_rotate(images, int(arg))

        elif cmd == "watermark":
            if not images: print("\n  No images loaded.\n")
            elif not arg: print("\n  Usage: watermark <text>   e.g. watermark Sabith\n")
            else: batch_watermark(images, arg)

        elif cmd == "thumbnail":
            if not images: print("\n  No images loaded.\n")
            else: batch_thumbnail(images)

        else:
            print(f"\n  Unknown command '{cmd}'. Type 'help'.\n")

if __name__ == "__main__":
    main()