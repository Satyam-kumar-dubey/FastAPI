
from fastapi import FastAPI
from fastapi import Request      #The request contains all the query parameters inside it.
from mockdata import Products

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

@app.post("/createData")
def create ():
    return {
        "message" : "Data created successfully"
    }