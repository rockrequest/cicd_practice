import qrcode

def is_valid_url(url):
    if len(url) > 8 and url[0:8] == "https://":
        return True
    return False

def make_qrcode(url, file_path="qrcode.png"):
        qr = qrcode.QRCode()
        qr.add_data(url)
        img = qr.make_image()
        img.save(file_path)
        return file_path

if __name__ == "__main__":
    url = input("Enter url: ")
    if is_valid_url(url):
        print("qr saved to: " + make_qrcode(url))
    else:
        print("Invalid url")
