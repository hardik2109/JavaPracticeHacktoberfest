# resize_images.py
from PIL import Image
from pathlib import Path
import sys

if len(sys.argv) < 4:
    print("Usage: python resize_images.py input_dir output_dir max_width")
    sys.exit(1)

in_dir = Path(sys.argv[1])
out_dir = Path(sys.argv[2])
max_w = int(sys.argv[3])
out_dir.mkdir(parents=True, exist_ok=True)

for img_path in in_dir.glob('*'):
    if img_path.suffix.lower() not in {'.png','.jpg','.jpeg'}:
        continue
    img = Image.open(img_path)
    w,h = img.size
    if w > max_w:
        new_h = int(h * (max_w / w))
        img = img.resize((max_w, new_h), Image.LANCZOS)
    img.save(out_dir / img_path.name)
    print("Saved:", img_path.name)
