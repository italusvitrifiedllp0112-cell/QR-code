from flask import Flask, render_template

app = Flask(__name__)

# Mock Database (Yahan aap Excel ya SQL database link kar sakte hain)
tiles_data = {
    "atlantica-crema": {
        "name": "Atlantica Crema",
        "features": ["Scratch Resistant", "Premium Polish"],
        "360_image": "/static/images/atlantica_360.jpg"
    },
    "breccia-natural": {
        "name": "Breccia Natural",
        "features": ["Stain Resistant", "Natural Stone Texture"],
        "360_image": "/static/images/breccia_360.jpg"
    }
}

@app.route('/tile/<tile_id>')
def show_tile(tile_id):
    tile = tiles_data.get(tile_id)
    if not tile:
        return "Tile not found", 404
    return render_template('viewer.html', tile=tile)

if __name__ == '__main__':
    app.run(debug=True)