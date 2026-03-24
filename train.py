"""
train.py
High accuracy spam detector
"""

import re
import string
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report

from config import DATA_PATH, MODEL_PATH, VEC_PATH


# -------------------
# CLEAN TEXT
# -------------------

def clean_text(text):

    text = text.lower()

    text = re.sub(r"\d+", "", text)

    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    text = re.sub(r"\s+", " ", text)

    return text.strip()


# -------------------
# LOAD DATA
# -------------------

print("Loading data")

df = pd.read_csv(DATA_PATH, encoding="latin-1")

df = df.iloc[:, :2]

df.columns = ["label", "message"]

df["label"] = df["label"].map(
    {"ham": 0, "spam": 1}
)

df["message"] = df["message"].apply(clean_text)


# -------------------
# SPLIT
# -------------------

X = df["message"]
y = df["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# -------------------
# TFIDF (STRONG)
# -------------------

vectorizer = TfidfVectorizer(
    stop_words="english",
    ngram_range=(1,2),
    max_features=10000
)

X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)


# -------------------
# MODEL (BEST FOR SPAM)
# -------------------

model = MultinomialNB()

model.fit(X_train_vec, y_train)


# -------------------
# EVAL
# -------------------

pred = model.predict(X_test_vec)

print("Accuracy:", accuracy_score(y_test, pred))

print(classification_report(y_test, pred))


# -------------------
# SAVE
# -------------------

joblib.dump(model, MODEL_PATH)
joblib.dump(vectorizer, VEC_PATH)

print("Saved")