from flask import Flask, render_template, request
import joblib
import numpy as np  

app = Flask(__name__)

@app.route("/")
def main():
    return render_template('index.html')

@app.route("/about")
def about_page():
    return render_template('about.html')

@app.route("/predict")
def predict_page():
    return render_template('predict.html')