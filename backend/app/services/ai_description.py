import os
import asyncio
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGO_URL)
db = client.erp_po_system
logs_collection = db.ai_logs

async def log_to_mongodb(data: dict):
    try:
        await logs_collection.insert_one(data)
    except Exception as e:
        print(f"MongoDB logging error: {e}")

# We can simulate the AI response if no API key is provided
def generate_product_description(name: str, category: str):
    # Mocking the AI response for now.
    descriptions = [
        f"This premium {name} is the perfect addition to your {category} collection, offering unmatched quality and durability.",
        f"Experience superior performance with our latest {name}, designed specifically for high-efficiency {category} workflows.",
        f"Elevate your business operations with this top-tier {name}, a versatile solution in the {category} space."
    ]
    
    import random
    desc = random.choice(descriptions)
    
    # Log to MongoDB asynchronously
    log_data = {
        "product_name": name,
        "category": category,
        "generated_description": desc,
        "timestamp": os.getlogin() # Just a placeholder for metadata
    }
    # Note: In a real FastAPI app, you'd use BackgroundTasks or an event loop
    # For now, we'll just queue it if possible
    try:
        loop = asyncio.get_event_loop()
        if loop.is_running():
            loop.create_task(log_to_mongodb(log_data))
    except Exception:
        pass
        
    return desc
