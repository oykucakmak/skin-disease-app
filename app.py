from flask import Flask, render_template, request, send_from_directory
from model import SkinDiseaseModel
import os
from werkzeug.utils import secure_filename
import numpy as np

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'


model = SkinDiseaseModel()
model.compile_model()
model.load_model('skin_model.h5')


class_names = ['akne', 'carcinoma', 'eczema', 'keratosis', 'milia', 'rosacea']

bilgi_aciklamalari = {
    "akne": "Akne, ciltte oluşan yağ bezi tıkanmaları ve iltihaplanmaları sonucu ortaya çıkan yaygın bir durumdur.",
    "carcinoma": "Karsinom, ciltte veya organların yüzeyinde gelişen kötü huylu tümör türüdür.",
    "eczema": "Egzama, ciltte kaşıntı, kızarıklık ve döküntüyle kendini gösteren iltihaplı bir deri hastalığıdır.",
    "keratosis": "Keratoz, ciltte sertleşmiş, kalınlaşmış bölgelerin oluştuğu genellikle iyi huylu deri lezyonlarıdır.",
    "milia": "Milia, özellikle göz çevresinde ortaya çıkan küçük beyaz kistlerdir.",
    "rosacea": "Rosacea, yüz bölgesinde kızarıklık, damar genişlemesi ve bazen sivilce benzeri belirtilerle görülen kronik bir cilt hastalığıdır."
}

@app.route('/', methods=['GET', 'POST'])
def index():
    prediction = None
    probabilities = None
    filename = None
    results = []
    bilgi_aciklama = None
    bilgi_linki = None

    if request.method == 'POST':
        if 'file' not in request.files:
            return render_template('index.html', error="Dosya seçilmedi.", results=results)

        file = request.files['file']
        if file.filename == '':
            return render_template('index.html', error="Dosya seçilmedi.", results=results)

        if file:
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)

            predicted_class_index, probs = model.predict(filepath)
            prediction = class_names[predicted_class_index]
            probabilities = [f"{p*100:.2f}%" for p in probs]
            results = list(zip(class_names, probabilities))

            bilgi_aciklama = bilgi_aciklamalari.get(prediction.lower(), None)
            bilgi_linki = f"https://www.google.com/search?q={prediction} cilt hastalığı"

    return render_template(
        'index.html',
        prediction=prediction,
        probabilities=probabilities,
        filename=filename,
        class_names=class_names,
        results=results,
        bilgi_aciklama=bilgi_aciklama,
        bilgi_linki=bilgi_linki
    )

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(os.path.join(app.root_path, 'uploads'), filename)

if __name__ == '__main__':
    os.makedirs('uploads', exist_ok=True)
    app.run(debug=True)
