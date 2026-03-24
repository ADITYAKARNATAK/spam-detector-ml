"""
app.py
Flask Web App
Clean backend
"""

from flask import Flask, render_template, request
from predict import predict_spam
from config import DEBUG


app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    result = ""

    try:

        if request.method == "POST":

            message = request.form.get("message")

            if message:

                result = predict_spam(message)

    except Exception as e:

        result = "Error"

        print(e)

    return render_template(
        "index.html",
        result=result
    )


if __name__ == "__main__":

    app.run(
        debug=DEBUG
    )