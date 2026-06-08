from flask import Flask
from flask import render_template
from flask import request

import os

from predict import detect_person

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/',
           methods=['GET', 'POST'])

def home():

    result = ""

    if request.method == 'POST':

        file = request.files['image']

        filepath = os.path.join(
            app.config['UPLOAD_FOLDER'],
            file.filename
        )

        file.save(filepath)

        result = detect_person(filepath)

    return render_template(
        'index.html',
        result=result
    )

if __name__ == '__main__':

    app.run(debug=True)