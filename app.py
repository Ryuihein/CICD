#import os #error declared but never used. 
#print("MOD\n") 
from flask import Flask, jsonify

app = Flask(__name__)


def calculate_total(prices):
    return sum(prices)


@app.route("/")
def home():
    return jsonify(message="Test MSG json")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
