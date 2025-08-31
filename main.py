import os
from flask import Flask, render_template, request, jsonify
from PIL import Image
import webcolors


app = Flask(__name__)

def closest_color(requested_color):
    min_colors = {}
    for name in webcolors.names("css3"):
        hex_value = webcolors.name_to_hex(name, spec="css3")
        r, g, b = webcolors.hex_to_rgb(hex_value)
        dist = ((r - requested_color[0]) ** 2 +
                (g - requested_color[1]) ** 2 +
                (b - requested_color[2]) ** 2)
        min_colors[dist] = name
    return min_colors[min(min_colors.keys())]


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        if 'image' not in request.files:
            return jsonify({'error':'No file uploaded'}),400
        file = request.files['image']
        image = Image.open(file).convert("RGB")

        colors = image.getcolors(maxcolors=1000000)
        if not colors:
            return jsonify({'error': 'Too many colors'}), 400

        colors = sorted(colors, key=lambda x:x[0], reverse=True)
        top_colors = [color[1] for color in colors[:10]]

        color_data = []
        for c in top_colors:
            try:
                name = webcolors.rgb_to_name(c)
            except ValueError:
                name = closest_color(c)
            color_data.append({"rgb": c, "name": name})

        return render_template("uploaded.html", colors=color_data)

    return render_template("ex_col.html")

if __name__ == "__main__":
    app.run(debug=True)
