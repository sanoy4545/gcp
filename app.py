from flask import Flask
import random

app = Flask(__name__)

quotes = [
    "Stay hungry, stay foolish.",
    "Code is like humor.",
    "Simplicity is the ultimate sophistication.",
    "Done is better than perfect."
]

@app.route("/")
def home():
    return {
        "quote": random.choice(quotes)
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)