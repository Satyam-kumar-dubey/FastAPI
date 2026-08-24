
from fastapi import FastAPI
from fastapi import Request      #The request contains all the query parameters inside it.
from mockdata import Products
from dtos import DTOS

app = FastAPI()

@app.get("/")
def welcome():
    return "This is the Welcome Screen of our FastAPI server"

@app.get("/contact")
def contact_page():
    return "This is the Contact Page of our FastAPI server"

## Path Parameters 
@app.get("/products/{product_id}")
def get_products(product_id: int):
    
    for OneProduct in Products:
        if OneProduct["id"] == product_id:
            return OneProduct
    
    return {
        "message" : "Product not found"
    }
    
## Query Parameters
@app.get("/about")
def greet(request: Request):
    query_params = dict(request.query_params)
    return f"Hi {query_params.get("name")} , Your age is {query_params.get("age")}"


## POST Method

@app.post("/createProduct")
def create_Product (product_data : DTOS):
    product_data = product_data.model_dump()
    Products.append(product_data)
    return {
        "message" : "Data created successfully",
        "data" : Products
    }
    
## Update (PUT) Method

@app.put("/update_product/{product_id}")
def update_product(product_data : DTOS, product_id: int):
    for index, oneProduct in enumerate(Products):
        if oneProduct.get("id") == product_id:
            Products[index] = product_data.model_dump()
            return {
                "message" : "Data updated successfully",
                "data" : product_data
            }
    
    return { "message" : "product is not found for this id"}


## Delete Method

@app.delete("/delete_product/{product_id}")
def delete_product(product_id : int):
    for index, oneProduct in enumerate(Products):
        if oneProduct.get("id") == product_id:
            deleted_product = Products.pop(index)
            return {
                "message" : "Data deleted successfully",
                "data" : deleted_product
            }
            
    return {"message": "Product not found with this id"}