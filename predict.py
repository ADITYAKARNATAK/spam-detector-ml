"""
predict.py
Reusable prediction module
"""

import joblib
import re
import string

from config import MODEL_PATH, VEC_PATH


# ----------------------------
# CLEAN
# ----------------------------

def clean_text(text):

    text = text.lower()

    text = re.sub(r"\d+", "", text)

    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    text = re.sub(r"\s+", " ", text)

    return text.strip()


# ----------------------------
# LOAD MODEL ONCE
# ----------------------------

print("Loading model...")

model = joblib.load(MODEL_PATH)
vectorizer = joblib.load(VEC_PATH)

print("Model ready")


# ----------------------------
# PREDICT FUNCTION
# ----------------------------

def predict_spam(text: str) -> str:

    text = clean_text(text)

    vec = vectorizer.transform([text])

    result = model.predict(vec)[0]

    if result == 1:
        return "SPAM ❌"
    else:
        return "NOT SPAM ✅"


# test mode

if __name__ == "__main__":

    while True:

        msg = input("Message: ")

        print(predict_spam(msg))