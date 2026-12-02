from flask import Flask, jsonify

app = Flask(__name__)


def calculate_total(prices):
    return sum(prices)

def discount():
    if code == "UwU":
        return round(total * 0.8 , 2)
    return total

@app.route("/")
def home():
    return jsonify(message="Test MSG json")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)