
from flask import Flask, jsonify

app = Flask(__name__)

products = [
    {"id": 1, "name": "Smart Watch", "price": 999},
    {"id": 2, "name": "Headphones", "price": 799},
    {"id": 3, "name": "Smart Phone", "price": 9999}
]

@app.route("/")
def home():
    return "Welcome to ShopEase E-Commerce Website!"

@app.route("/products")
def get_products():
    return jsonify(products)

if __name__ == "__main__":
    app.run(debug=True)
