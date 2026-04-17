from fastapi import FastAPI
from models import product
from database import session, engine
import database_models


app = FastAPI()

database_models.Base.metadata.create_all(bind=engine)

# @app.get("/")
# def greet():
#     return "welcome gayss"

@app.get("/")
def Welcome():
    return "welcome to my API"


@app.get("/products")
def get_all_products():
    db = session()
    db.query()
    return products

products = [
    product(id = 1,name = "phone", description = " budget phone" , price =  99.10, quantity =  10),
    product(id = 2,name = "iphone", description = " budget iiphone" , price =  9999, quantity =  10),
   

]

def init_db():
    db = session()

    count = db.query(database_models.product).count

    if count == 0:

        for product in products:
            db.add(database_models.product(**product.model_dump()))
        db.commit()


init_db()

@app.get("/product/{id}")
def get_product_by_id(id: int):
    for product in products:
        if product.id == id:
            return product
    
    return "product out of range"


@app.post("/product")   
def add_product(product:product):
    products.append(product)
    return product

@app.put("/producr")
def update_product(id : int , product : product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = product
            return "product updated successfully"
    return "product not found "


@app.delete("/product")
def delete_product(id: int):
    for i in range(len(products)):

        if products[i].id == id:
            del products[i]
            return "product deleted succesfully"
    return ("product not found ")

    


# CRUD operation 
'''
GET : Read -- to featch data
PUT : Update
post : Create
Delete : Delete  
'''











