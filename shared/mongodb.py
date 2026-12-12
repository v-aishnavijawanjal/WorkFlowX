
from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017/"

client = MongoClient(MONGO_URI)

db = client["workflowx_db"]

employees_collection = db["employees"]
projects_collection = db["projects"]
tasks_collection = db["tasks"]

attendance_collection = db["attendance"]
leave_requests_collection = db["leave_requests"]

notifications_collection = db["notifications"]
reports_collection = db["reports"]
settings_collection = db["settings"]

try:
    client.admin.command("ping")
    print("MongoDB Connected Successfully!")
    print("Database: workflowx_db")
    print("Collection: employees")
except Exception as e:
    print("MongoDB Connection Failed:", e)
