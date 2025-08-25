import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.preprocessing.image import ImageDataGenerator
import numpy as np
import os

class SkinDiseaseModel:
    def __init__(self, input_shape=(224, 224, 3), num_classes=6):
        self.input_shape = input_shape
        self.num_classes = num_classes
        self.model = self._build_model()
        
    def _build_model(self):
        """
        Builds a CNN model for skin disease classification
        """
        model = models.Sequential([
            
            layers.Conv2D(32, (3, 3), activation='relu', input_shape=self.input_shape),
            layers.MaxPooling2D((2, 2)),
            
           
            layers.Conv2D(64, (3, 3), activation='relu'),
            layers.MaxPooling2D((2, 2)),
            
            
            layers.Conv2D(128, (3, 3), activation='relu'),
            layers.MaxPooling2D((2, 2)),
            
            
            layers.Conv2D(256, (3, 3), activation='relu'),
            layers.MaxPooling2D((2, 2)),
            
            
            layers.Flatten(),
            layers.Dense(512, activation='relu'),
            layers.Dropout(0.5),
            layers.Dense(self.num_classes, activation='softmax')
        ])
        
        return model
    
    def compile_model(self, learning_rate=0.001):
        """
        Compiles the model with appropriate optimizer and loss function
        """
        self.model.compile(
            optimizer=tf.keras.optimizers.Adam(learning_rate=learning_rate),
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )
    
    def train(self, train_dir, validation_dir, batch_size=32, epochs=20):
        """
        Trains the model using the provided training and validation data
        """
        
        train_datagen = ImageDataGenerator(
            rescale=1./255,
            rotation_range=20,
            width_shift_range=0.2,
            height_shift_range=0.2,
            horizontal_flip=True,
            fill_mode='nearest'
        )
        
        
        validation_datagen = ImageDataGenerator(rescale=1./255)
        
        
        train_generator = train_datagen.flow_from_directory(
            train_dir,
            target_size=(self.input_shape[0], self.input_shape[1]),
            batch_size=batch_size,
            class_mode='categorical'
        )
        
        validation_generator = validation_datagen.flow_from_directory(
            validation_dir,
            target_size=(self.input_shape[0], self.input_shape[1]),
            batch_size=batch_size,
            class_mode='categorical'
        )
        
        
        history = self.model.fit(
            train_generator,
            steps_per_epoch=train_generator.samples // batch_size,
            epochs=epochs,
            validation_data=validation_generator,
            validation_steps=validation_generator.samples // batch_size
        )
        
        return history
    
    def predict(self, image_path='train_data/Acne/Acne_1.jpg', temperature=0.2):
        """
        Makes a prediction on a single images
        with temperature scaling for sharper probabilities.
        """
        from tensorflow.keras.preprocessing import image
        import numpy as np

        
        img = image.load_img(image_path, target_size=(180, 180))
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0)
        img_array = img_array / 255.0

        
        raw_preds = self.model.predict(img_array)[0]

        
        scaled_preds = np.exp(raw_preds / temperature) / np.sum(np.exp(raw_preds / temperature))

        predicted_class = np.argmax(scaled_preds)

        return predicted_class, scaled_preds
    
    def save_model(self, model_path):
        """
        Saves the model to the specified path
        """
        try:
            
            self.model.save_weights(model_path)
            print(f"Model weights successfully saved to {model_path}")
        except Exception as e:
            print(f"Error saving model: {str(e)}")
            
            try:
                import tensorflow as tf
                tf.keras.models.save_model(self.model, model_path, save_format='tf')
                print(f"Model successfully saved using alternative method to {model_path}")
            except Exception as e2:
                print(f"All saving attempts failed: {str(e2)}")
                raise
    
    def load_model(self, model_path):
        """
        Loads a pre-trained model from the specified path
        """
        self.model = tf.keras.models.load_model(model_path)

def my_function():
    pass  
