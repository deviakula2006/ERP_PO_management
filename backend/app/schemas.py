from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

# Vendor Schemas
class VendorBase(BaseModel):
    name: str
    contact: Optional[str] = None
    rating: Optional[float] = 0.0

class VendorCreate(VendorBase):
    pass

class Vendor(VendorBase):
    vendor_id: int
    created_at: datetime

    class Config:
        from_attributes = True

# Product Schemas
class ProductBase(BaseModel):
    name: str
    sku: str
    unit_price: float
    stock_level: Optional[int] = 0
    description: Optional[str] = None
    category: Optional[str] = None

class ProductCreate(ProductBase):
    pass

class Product(ProductBase):
    product_id: int
    created_at: datetime

    class Config:
        from_attributes = True

# Purchase Order Item Schemas
class POItemBase(BaseModel):
    product_id: int
    quantity: int
    unit_price: float

class POItemCreate(POItemBase):
    pass

class POItem(POItemBase):
    item_id: int
    po_id: int
    subtotal: float

    class Config:
        from_attributes = True

# Purchase Order Schemas
class POCreate(BaseModel):
    vendor_id: int
    items: List[POItemCreate]

class POUpdateStatus(BaseModel):
    status: str

class PO(BaseModel):
    po_id: int
    reference_no: str
    vendor_id: int
    subtotal: float
    tax_amount: float
    total_amount: float
    status: str
    created_at: datetime
    items: List[POItem]

    class Config:
        from_attributes = True

# User Schemas
class UserBase(BaseModel):
    username: str
    email: str

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

# Auth Schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None
