import qrcode

url = input("Enter URL: ")
if len(url) > 8 and url[0:8] == "https://":
    file_path = "qrcode.png"
    qr = qrcode.QRCode()
    qr.add_data(url)

    img = qr.make_image()
    img.save(file_path)
    print("QR Code saved to " + file_path)
else:
    print("Invalid URL")

