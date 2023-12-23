from flask import Flask, jsonify

app = Flask(__name__)

# Mock data for products
products = [
    {"id": 1, "name": "Product 1", "price": 100},
    {"id": 2, "name": "Product 2", "price": 150},
    {"id": 3, "name": "Product 3", "price": 200}
]

@app.route('/products', methods=['GET'])
def get_products():
    return jsonify(products)

if __name__ == '__main__':
    app.run(debug=True)