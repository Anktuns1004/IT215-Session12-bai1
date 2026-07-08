from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db, engine, Base
from schemas import ProductUpdate
import services

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.put("/products/{product_id}")
def update_product(product_id: int, product_update: ProductUpdate, db: Session = Depends(get_db)):
    updated_product = services.update_product_service(
        db=db, 
        product_id=product_id, 
        product_data=product_update
    )


    if not updated_product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    return {
        "message": "Product updated successfully",
        "data": {
            "id": updated_product.id,
            "name": updated_product.name,
            "price": updated_product.price
        }
    }