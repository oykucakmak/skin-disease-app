from tensorflow.keras.models import load_model
import numpy as np
from tensorflow.keras.preprocessing import image
import os

# Modeli yükle
print("Model yükleniyor...")
model = load_model('skin_model.h5')

# Sınıf isimleri
class_names = ['akne', 'carcinoma', 'eczema', 'keratosis', 'milia', 'rosacea']

# Doğru ve yanlış tahmin sayılarını tutacak değişkenler
total_predictions = 0
correct_predictions = 0

# Her sınıf için doğruluk oranlarını tutacak sözlük
class_accuracies = {name: {'correct': 0, 'total': 0} for name in class_names}

# Veri dizini
data_dir = 'train_data'

print("\nModel test ediliyor...")
print("-" * 50)

# Her sınıf için test et
for class_idx, class_name in enumerate(class_names):
    class_dir = os.path.join(data_dir, class_name)
    if not os.path.exists(class_dir):
        print(f"Uyarı: {class_dir} dizini bulunamadı")
        continue
    
    print(f"\n{class_name} sınıfı test ediliyor...")
    
    # Sınıftaki her görüntü için
    for img_name in os.listdir(class_dir):
        if not img_name.lower().endswith(('.png', '.jpg', '.jpeg')):
            continue
        
        img_path = os.path.join(class_dir, img_name)
        
        try:
            # Görüntüyü yükle ve ön işle
            img = image.load_img(img_path, target_size=(180, 180))
            img_array = image.img_to_array(img)
            img_array = np.expand_dims(img_array, axis=0)
            img_array = img_array / 255.0
            
            # Tahmin yap
            predictions = model.predict(img_array, verbose=0)
            predicted_class = np.argmax(predictions[0])
            
            # Sonuçları güncelle
            total_predictions += 1
            class_accuracies[class_name]['total'] += 1
            
            if predicted_class == class_idx:
                correct_predictions += 1
                class_accuracies[class_name]['correct'] += 1
                
        except Exception as e:
            print(f"Hata: {img_path} işlenirken bir sorun oluştu")
            continue

# Sonuçları göster
print("\nTest Sonuçları:")
print("-" * 50)

# Genel doğruluk oranı
if total_predictions > 0:
    overall_accuracy = (correct_predictions / total_predictions) * 100
    print(f"\nGenel Doğruluk Oranı: %{overall_accuracy:.2f}")
    print(f"Toplam Test Edilen Görüntü: {total_predictions}")
    print(f"Doğru Tahmin: {correct_predictions}")
    print(f"Yanlış Tahmin: {total_predictions - correct_predictions}")
    
    # Her sınıf için doğruluk oranları
    print("\nSınıf Bazında Doğruluk Oranları:")
    print("-" * 30)
    for class_name in class_names:
        if class_accuracies[class_name]['total'] > 0:
            class_accuracy = (class_accuracies[class_name]['correct'] / 
                            class_accuracies[class_name]['total']) * 100
            print(f"{class_name}: %{class_accuracy:.2f} "
                  f"({class_accuracies[class_name]['correct']}/{class_accuracies[class_name]['total']})")
else:
    print("Hiçbir görüntü test edilemedi!")