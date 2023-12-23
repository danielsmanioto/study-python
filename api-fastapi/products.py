from fastapi import FastAPI

app = FastAPI()

# Example product data
products = [
    {"id": 1, "name": "Laptop", "price": 999.99},
    {"id": 2, "name": "Smartphone", "price": 499.99},
    {"id": 3, "name": "Tablet", "price": 299.99},
]

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/products/")
def get_products():
    return {"products": products}

@app.get("/products/{product_id}")
def get_product(product_id: int):
    product = next((product for product in products if product["id"] == product_id), None)
    if product:
        return product
    return {"error": "Product not found"}, 404