from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

client = MongoClient(os.getenv("MONGODB_URI"))
db = client.intentos

# Collections
goals_collection = db.goals
actions_collection = db.actions
outcomes_collection = db.outcomes
