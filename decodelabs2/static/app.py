# app.py

from flask import Flask, render_template, request
from PIL import Image, ImageDraw, ImageFont
import os
from datetime import datetime

app = Flask(__name__)

GENERATED_FOLDER = "static/generated"

if not os.path.exists(GENERATED_FOLDER):
    os.makedirs(GENERATED_FOLDER)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():

    text = request.form.get('text')

    bg_color = request.form.get('bgcolor')
    text_color = request.form.get('textcolor')

    img = Image.new('RGB', (1200, 400), color=bg_color)

    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype("arial.ttf", 52)
    except:
        font = ImageFont.load_default()

    draw.text((60, 150), text, fill=text_color, font=font)

    filename = f"{datetime.now().strftime('%Y%m%d%H%M%S')}.png"

    filepath = os.path.join(GENERATED_FOLDER, filename)

    img.save(filepath)

    return render_template(
        'index.html',
        generated_image=filepath
    )

if __name__ == "__main__":
    app.run(debug=True)