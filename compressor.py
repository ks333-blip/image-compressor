import os
from PIL import Image

def resize_and_compress(input_folder, output_folder, width=800, quality=70):
    """Resize and compress all images in a folder."""

    # Create output folder if not exists
    os.makedirs(output_folder, exist_ok=True)

    # Accepted image formats
    supported_ext = [".jpg", ".jpeg", ".png", ".webp"]

    # Loop through all files in the input folder
    for filename in os.listdir(input_folder):
        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        if ext not in supported_ext:
            continue  # Skip non-image files

        input_path = os.path.join(input_folder, filename)
        output_path = os.path.join(output_folder, filename)

        img = Image.open(input_path)

        # Resize while keeping aspect ratio
        img.thumbnail((width, width))

        # Save with compression
        if ext in [".jpg", ".jpeg"]:
            img.save(output_path, "JPEG", quality=quality)
        else:
            img.save(output_path, quality=quality)

        print(f"Processed → {filename}")

    print("\n✔ All images resized and compressed successfully!")
