


from flask import Flask, request, render_template, send_file
import qrcode
import io

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    url = request.form["url"]

    qr = qrcode.QRCode()
    qr.add_data(url)
    qr.make()

    img = qr.make_image()

    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)

    return send_file(buffer, mimetype="image/png")

if __name__ == "__main__":
    app.run(debug=True)

# import io
# import qrcode
# from flask import Flask, render_template, request, send_file

# app = Flask(__name__)


# @app.route("/")
# def home():
#     return render_template("template\\index.html")


# @app.route("/generate", methods=["POST"])
# def generate():
#     url = request.form["url"]

#     # FIXED: Capitalized the 'C' in QRCode
#     qr = qrcode.QRCode()
#     qr.add_data(url)
#     qr.make(fit=True)

#     img = qr.make_image()

#     buffer = io.BytesIO()
#     img.save(buffer, format="PNG")
#     buffer.seek(0)

#     return send_file(buffer, mimetype="image/png")


# if __name__ == "__main__":
#     app.run(debug=True)


# import qrcode

# url = input("Enter your Url: ").strip()
# file_path = "C:\\Users\\Pepper_Lee\\Desktop\\qrcode.png"

# # Fixed the capital 'C' in QRCode
# qr = qrcode.QRCode(
#     version=1,
#     box_size=10,
#     border=4
# )
# qr.add_data(url)
# qr.make(fit=True) # Added this step to compile the data

# img = qr.make_image(fill_color="black", back_color="white")
# img.save(file_path)

# print("Qr Code was generated!!")
