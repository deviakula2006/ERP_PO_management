from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routes import vendors, products, orders, auth as auth_routes

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="ERP Purchase Order System")

# CORS Setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(auth_routes.router)
app.include_router(vendors.router)
app.include_router(products.router)
app.include_router(orders.router)

@app.get("/")
def home():
    return {"message": "ERP PO System API Running"}