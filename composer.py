from PIL import Image
import os


input_folder = "input_images"
output_folder = "compressed_images"

os.makedirs(output_folder, exist_ok=True)
MAX_SIZE = (100)

for filename in os.listdir(input_folder):
    if filename.endswith((".jpg", ".jpeg", ".png")):
        input_path = os.path.join(input_folder, filename)
        output_path = os.path.join(output_folder, filename)

        try:
            img = Image.open(input_path)

            if img.mode in ("RGBA", "P"):
                img = img.convert("RGB")

            quality = 95

            while quality >= 65:
                img.save(output_path, "JPEG", quality=quality, optimize=True)
                
                size_kb = os.path.getsize(output_path) / 1024
                
                if size_kb <= MAX_SIZE:
                    break

                quality -= 5

                print(f"{filename}")
                print(f"Compressed Size: {size_kb:.2f}) KB")
                print(f"Final Quality: {quality}")
                print("-" * 30)

        except Exception as e:
            print(f"Error processing {filename}: {e}")

print("*" * 80)
print("All images have been processed and saved to the compressed_images folder.")
print("*" * 80)
    







