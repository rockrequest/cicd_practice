import qrcode

url = input("Enter URL: ")
file_path = "qrcode.png"
qr = qrcode.QRCode()
qr.add_data(url)

img = qr.make_image()
img.save(file_path)
