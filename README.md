# Cilt Hastalığı Teşhis Uygulaması

Bu proje, derin öğrenme kullanarak cilt hastalıklarını teşhis eden bir web uygulamasıdır.

## Özellikler

- Kullanıcı dostu web arayüzü
- Cilt fotoğraflarını analiz etme
- 7 farklı cilt hastalığını teşhis edebilme
- Gerçek zamanlı sonuçlar
- Güven skoru ve olasılık dağılımı

## Kurulum

1. Python 3.8 veya üstü sürümünü yükleyin
2. Gerekli paketleri yükleyin:
   ```bash
   pip install -r requirements.txt
   ```

## Kullanım

1. Uygulamayı başlatın:
   ```bash
   python app.py
   ```

2. Web tarayıcınızda `http://localhost:5000` adresine gidin

3. Arayüzdeki talimatları takip ederek cilt fotoğrafınızı yükleyin

4. Sonuçları görüntüleyin

## Desteklenen Hastalıklar

- Akne
- Dermatit
- Egzama
- Melanom
- Sedef Hastalığı
- Rosacea
- Vitiligo

## Model Eğitimi

Modeli kendi veri setinizle eğitmek için:

1. Eğitim ve doğrulama veri setlerinizi hazırlayın
2. `model.py` dosyasındaki `SkinDiseaseModel` sınıfını kullanarak modeli eğitin
3. Eğitilmiş modeli kaydedin
4. `app.py` dosyasında model yolunu güncelleyin

## Güvenlik Notları

- Bu uygulama sadece ön teşhis amaçlıdır
- Kesin teşhis için mutlaka bir dermatoloğa başvurun
- Kişisel verilerinizi korumak için güvenli bir şekilde kullanın

## Lisans

MIT 

## Directory Structure

```
cilt/
├── train_data/           # Training images directory
│   ├── melanoma/        # Melanoma skin disease images
│   └── nevus/          # Nevus (mole) images
├── val_data/            # Validation images directory
│   ├── melanoma/       # Melanoma validation images
│   └── nevus/         # Nevus validation images
├── model.py            # Model implementation
├── train_and_save_model.py  # Training script
└── requirements.txt    # Project dependencies
```

## How to Use

1. **Prepare Your Data:**
   - Place your training images in the `train_data` directory
   - Place your validation images in the `val_data` directory
   - Each disease type should have its own subdirectory
   - Images should be in JPG or PNG format

2. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Train the Model:**
   ```bash
   python train_and_save_model.py
   ```
   This will:
   - Train the model on your images
   - Save the trained model as `skin_disease_model.h5`

4. **Use the Model:**
   The trained model can be loaded and used for predictions in your application.

## Image Requirements
- Recommended size: 224x224 pixels
- Format: JPG or PNG
- Color: RGB (3 channels)
- Each image should be clearly labeled and placed in the correct disease category folder 