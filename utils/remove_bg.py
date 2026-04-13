from rembg import remove
from PIL import Image
import io
import os

def remove_background(input_path, output_path):
    with open(input_path, "rb") as f:
        input_data = f.read()

    output_data = remove(input_data)

    image = Image.open(io.BytesIO(output_data)).convert("RGBA")

    # 🔥 FORCE SAVE AS PNG
    if not output_path.endswith(".png"):
        output_path = output_path + ".png"

    image.save(output_path)

    print("✅ Saved clean image at:", output_path)

    return output_path