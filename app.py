from flask import Flask,jsonify,send_from_directory
import random
app = Flask(__name__)
quotes = [
    {"q": "Believe you can.", "a": "Theodore Roosevelt"},
    {"q": "Dream big.", "a": "Unknown"},
    {"q": "Act now.", "a": "Anonymous"},
    {"q": "Stay positive.", "a": "Unknown"},
]
@app.route("/")
def home():
    return send_from_directory(".","index.html")
@app.route("/style.css")
def css():
    return send_from_directory(".","style.css")
@app.route("/script.js")
def js():
    return send_from_directory(".","script.js")
@app.route("/quote")
def quote():
    q=random.choice(quotes)
    return jsonify(q)
app.run(debug=True)
