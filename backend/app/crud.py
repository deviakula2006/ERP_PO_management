from sqlalchemy.orm import Session
from . import models, schemas, auth
import uuid

# User CRUD
def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def get_user_by_username_or_email(db: Session, login_id: str):
    return db.query(models.User).filter(
        (models.User.username == login_id) | (models.User.email == login_id)
    ).first()

def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = auth.pwd_context.hash(user.password)
    db_user = models.User(
        username=user.username,
        email=user.email,
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# Vendor CRUD
def get_vendors(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Vendor).offset(skip).limit(limit).all()

def create_vendor(db: Session, vendor: schemas.VendorCreate):
    db_vendor = models.Vendor(**vendor.model_dump())
    db.add(db_vendor)
    db.commit()
    db.refresh(db_vendor)
    return db_vendor

def update_vendor(db: Session, vendor_id: int, vendor_update: schemas.VendorCreate):
    db_vendor = db.query(models.Vendor).filter(models.Vendor.vendor_id == vendor_id).first()
    if db_vendor:
        for key, value in vendor_update.model_dump().items():
            setattr(db_vendor, key, value)
        db.commit()
        db.refresh(db_vendor)
    return db_vendor

def delete_vendor(db: Session, vendor_id: int):
    db_vendor = db.query(models.Vendor).filter(models.Vendor.vendor_id == vendor_id).first()
    if db_vendor:
        db.delete(db_vendor)
        db.commit()
        return True
    return False

# Product CRUD
def get_products(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Product).offset(skip).limit(limit).all()

def create_product(db: Session, product: schemas.ProductCreate):
    db_product = models.Product(**product.model_dump())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

def update_product(db: Session, product_id: int, product_update: schemas.ProductCreate):
    db_product = db.query(models.Product).filter(models.Product.product_id == product_id).first()
    if db_product:
        for key, value in product_update.model_dump().items():
            setattr(db_product, key, value)
        db.commit()
        db.refresh(db_product)
    return db_product

def delete_product(db: Session, product_id: int):
    db_product = db.query(models.Product).filter(models.Product.product_id == product_id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return True
    return False

# Purchase Order CRUD
def get_orders(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.PurchaseOrder).offset(skip).limit(limit).all()

def get_order(db: Session, po_id: int):
    return db.query(models.PurchaseOrder).filter(models.PurchaseOrder.po_id == po_id).first()

def create_order(db: Session, order_in: schemas.POCreate):
    # Calculate subtotal
    subtotal = 0.0
    items_to_create = []
    
    for item in order_in.items:
        item_subtotal = item.quantity * item.unit_price
        subtotal += item_subtotal
        items_to_create.append({
            "product_id": item.product_id,
            "quantity": item.quantity,
            "unit_price": item.unit_price,
            "subtotal": item_subtotal
        })
    
    tax_amount = subtotal * 0.05
    total_amount = subtotal + tax_amount
    
    db_order = models.PurchaseOrder(
        reference_no=f"PO-{uuid.uuid4().hex[:8].upper()}",
        vendor_id=order_in.vendor_id,
        subtotal=subtotal,
        tax_amount=tax_amount,
        total_amount=total_amount,
        status="Pending"
    )
    
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    
    for item_data in items_to_create:
        db_item = models.PurchaseOrderItem(
            po_id=db_order.po_id,
            **item_data
        )
        db.add(db_item)
    
    db.commit()
    db.refresh(db_order) # Hydrate the items relationship
    
    # Notify Node.js microservice
    import requests
    try:
        requests.post("http://localhost:3000/notify", json={
            "message": f"New Purchase Order Created: {db_order.reference_no}",
            "po_id": db_order.po_id,
            "status": db_order.status
        }, timeout=1)
    except Exception:
        pass
        
    return db_order

def delete_order(db: Session, po_id: int):
    db_order = db.query(models.PurchaseOrder).filter(models.PurchaseOrder.po_id == po_id).first()
    if db_order:
        db.delete(db_order)
        db.commit()
        return True
    return False
