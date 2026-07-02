import qrcode

url = input("Enter your Url: ").strip()
file_path = "C:\\Users\\Pepper_Lee\\Desktop\\shalomm.png"

qr = qrcode.QRCode()
qr.add_data(url)
qr.make()

img = qr.make_image()
img.save(file_path)

print("Qr Code was generated!!")