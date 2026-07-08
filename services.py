from sqlalchemy.orm import Session
from models import ProductModel
from schemas import ProductUpdate

def update_product_service(db: Session, product_id: int, product_data: ProductUpdate):
    product = db.query(ProductModel).filter(ProductModel.id == product_id).first()
    
    if not product:
        return None 
    product.name = product_data.name
    product.price = product_data.price
    db.commit()
    db.refresh(product)
    
    return product