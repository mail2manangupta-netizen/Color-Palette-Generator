from flask import render_template, request, Flask
from PIL import Image
import numpy as np
from sklearn.cluster import KMeans

app = Flask(__name__)

@app.route('/')
def main():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['image']

    if file:
        img = Image.open(file)
        img = img.resize((150, 150))

        pixels = np.array(img)
        pixels = pixels.reshape(-1, 3)

        kmeans = KMeans(n_clusters=10, n_init=10, random_state=42)
        kmeans.fit(pixels)

        colors = kmeans.cluster_centers_.astype(int)

        hex_colors = [
            '#%02x%02x%02x' % tuple(color)
            for color in colors
        ]

        return render_template("result.html", colors=hex_colors)

    return "No file uploaded"

if __name__ == "__main__":
    app.run()