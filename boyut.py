from PIL import Image
import os


root_dir = "Skin_Conditions"  


image_sizes = []

for subdir, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith(".jpg") or file.endswith(".png"):
            img_path = os.path.join(subdir, file)
            try:
                with Image.open(img_path) as img:
                    image_sizes.append(img.size)  
            except Exception as e:
                print(f"Hata: {img_path} - {e}")


unique_sizes = set(image_sizes)
print(f"{len(unique_sizes)} farklı boyut var:")
for size in unique_sizes:
    print(size)