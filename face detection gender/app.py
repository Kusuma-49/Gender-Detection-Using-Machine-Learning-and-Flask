# app.py
from flask import Flask, render_template, request
from model import predict_gender
import random

app = Flask(__name__)

names = ["Rahul","Arjun","Rohit","Aman","Karan",
         "Sneha","Priya","Kavya","Anjali","Meena"]

@app.route("/", methods=["GET","POST"])
def home():
    result = ""

    if request.method == "POST":
        name = random.choice(names)
        gender = predict_gender(name)

        result = f"Name: {name} | Gender: {gender}"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)