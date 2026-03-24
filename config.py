import os

BASE_DIR = os.path.dirname(__file__)

DATA_PATH = os.path.join(BASE_DIR, "data/spam.csv")

MODEL_PATH = os.path.join(BASE_DIR, "model/model.pkl")

VEC_PATH = os.path.join(BASE_DIR, "model/vectorizer.pkl")

DEBUG = True