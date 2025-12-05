from motor.motor_asyncio import AsyncIOMotorClient
from app.config import settings

class MongoDB:
    client: AsyncIOMotorClient = None
    db = None

    def connect(self):
        """Establishes connection to MongoDB."""
        print(f"🔌 Connecting to MongoDB at {settings.MONGO_URI}...")
        self.client = AsyncIOMotorClient(settings.MONGO_URI)
        self.db = self.client[settings.DB_NAME]
        print("✅ MongoDB Connected.")

    def close(self):
        """Closes the connection."""
        if self.client:
            self.client.close()
            print("zz MongoDB Connection Closed.")

# Singleton instance
db = MongoDB()