from PIL import Image
import os

# Orijinal veri seti klasörü
input_dir = "Skin_Conditions"
# Yeniden boyutlandırılmış görsellerin kaydedileceği klasör
output_dir = "Skin_Resized"

# Hedef boyut
target_size = (180, 180)

# Klasörleri tara ve tüm görselleri yeniden boyutlandır
for root, dirs, files in os.walk(input_dir):
    for file in files:
        if file.lower().endswith((".jpg", ".png", ".jpeg")):
            img_path = os.path.join(root, file)

            # Hedef klasörü oluştur
            rel_path = os.path.relpath(root, input_dir)
            save_folder = os.path.join(output_dir, rel_path)
            os.makedirs(save_folder, exist_ok=True)

            # Görseli aç ve yeniden boyutlandır
            try:
                img = Image.open(img_path)
                img = img.resize(target_size)
                save_path = os.path.join(save_folder, file)
                img.save(save_path)
            except Exception as e:
                print(f"Hata oluştu: {img_path} - {e}")

print("✅ Tüm görseller 180x180 olarak 'Skin_Resized' klasörüne kaydedildi.")
