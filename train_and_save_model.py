from model import SkinDiseaseModel
import os


train_dir = 'train_data'
validation_dir = 'val_data'


os.makedirs('models', exist_ok=True)

model = SkinDiseaseModel()
model.compile_model()


model.train(train_dir, validation_dir, batch_size=32, epochs=5)


model_path = os.path.join('models', 'skin_disease_model.keras')
model.save_model(model_path)

print(f'Model trained and saved to {model_path}')