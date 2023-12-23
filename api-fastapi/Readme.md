`pip install fastapi uvicorn`

`python3 products.py`

`uvicorn products:app --reload`

# END POINS

`GET /products/ returns a list of all products.`
`GET /products/{product_id} returns a single product by its ID or an error message if the product is not found.`
