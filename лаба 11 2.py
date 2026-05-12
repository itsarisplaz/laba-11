from PIL import Image
import os
folder = "input"
for file in os.listdir(folder):
    if file.endswith(".jpg") or file.endswith(".png"):
        img = Image.open(f"{folder}/{file}")
        img.show()
        print(file, img.size, img.format, img.mode)