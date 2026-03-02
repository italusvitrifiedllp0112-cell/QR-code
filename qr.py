import qrcode

# Link format: http://[your-ip]/tile/atlantica-crema
tile_id = "atlantica-crema"
url = f"http://127.0.0.1:5000/tile/{tile_id}"

qr = qrcode.make(url)
qr.save(f"{tile_id}_qr.png")
print(f"QR Code for {tile_id} generated!")