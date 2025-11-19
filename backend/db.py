import os
from pymongo import MongoClient
from bson.objectid import ObjectId
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

# Configuration
MONGO_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
DB_NAME = "code_review_db"

class Database:
    def __init__(self):
        self.client = None
        self.db = None
        self.reviews = None

    def connect(self):
        try:
            self.client = MongoClient(MONGO_URL)
            self.db = self.client[DB_NAME]
            self.reviews = self.db.reviews
            logger.info(f"Connected to MongoDB at {MONGO_URL}")
        except Exception as e:
            logger.error(f"Failed to connect to MongoDB: {e}")
            raise

    def create_review_job(self, diff_text: str, model: str):
        """
        Creates a new review job in the database.
        """
        job = {
            "diff_text": diff_text,
            "model": model,
            "status": "queued",  # queued, processing, completed, failed
            "created_at": datetime.utcnow(),
            "result": None,
            "error": None
        }
        result = self.reviews.insert_one(job)
        return str(result.inserted_id)

    def get_review_job(self, job_id: str):
        """
        Retrieves a review job by ID.
        """
        try:
            return self.reviews.find_one({"_id": ObjectId(job_id)})
        except Exception:
            return None

    def update_job_status(self, job_id: str, status: str, result=None, error=None):
        """
        Updates the status and result of a job.
        """
        update_data = {
            "status": status,
            "updated_at": datetime.utcnow()
        }
        if result:
            update_data["result"] = result
        if error:
            update_data["error"] = error

        self.reviews.update_one(
            {"_id": ObjectId(job_id)},
            {"$set": update_data}
        )

# Global database instance
db = Database()
