from datetime import datetime
import uuid

def build_new_lead(data: dict):
    return {
        "lead_id": str(uuid.uuid4()),
        "reference_id": str(uuid.uuid4()),
        "full_name": data["full_name"],
        "email": data["email"],
        "phone": data["phone"],
        "trip_details": {},
        "submitted": False,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow(),
        "status": "initialized"
    }