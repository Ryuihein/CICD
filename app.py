from flask import Flask, jsonify

app = Flask(__name__)


def calculate_total(prices):
    return sum(prices)


def discount(total, code=""):
    if code == "UwU":
        return round(total * 0.8, 2)
    return round(total, 2)


@app.route("/")
def home():
    return jsonify(message="Test MSG json")


@app.route("/checkout")
def checkout():
    subtotal = calculate_total([100, 50])
    final_total = discount(subtotal, code="UwU")
    print(">>>UwU patch\n")
    return jsonify(subtotal=subtotal, final_total=final_total)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
