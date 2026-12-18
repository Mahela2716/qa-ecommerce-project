from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to our E-Commerce API"}

@app.get("/products")
def get_products(limit: int = 2, skip: int = 0):
    return {
        "products": [
            {
                "id": 1,
                "name": "iPhone 16",
                "price": 250000
            },
            {
                "id": 2,
                "name": "Samsung S25",
                "price": 200000
            }
        ][skip:skip + limit]
    }

@app.get("/products/{product_id}")
def get_product(product_id: int):

    if product_id == 1:
        return {
            "product_id": 1,
            "name": "iPhone 16",
            "price": 250000
        }

    elif product_id == 2:
        return {
            "product_id": 2,
            "name": "Samsung S25",
            "price": 200000
        }

    else:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )



