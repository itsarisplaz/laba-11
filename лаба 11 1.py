from PIL import Image, ImageFilter
import os
os.makedirs("output", exist_ok=True)
for file in os.listdir("input"):
    if file.endswith(".jpg"):
        img = Image.open(f"input/{file}")
        img2 = img.filter(ImageFilter.SHARPEN)
        img2.save(f"output/{file}")