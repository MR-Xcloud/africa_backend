# from fastapi import APIRouter, HTTPException
# from app.database import get_collection
# from app.schemas.lead_schema import (
#     LeadInitSchema,
#     LeadUpdateSchema,
#     LeadSubmitSchema
# )
# from app.models.lead_model import build_new_lead
# from datetime import datetime

# router = APIRouter(prefix="/api/leads", tags=["Leads"])

# leads_collection = get_collection("leads")


# # 1️⃣ Initialize Lead
# @router.post("/init")
# async def init_lead(data: LeadInitSchema):
#     new_lead = build_new_lead(data.dict())

#     await leads_collection.insert_one(new_lead)

#     return {
#         "lead_id": new_lead["lead_id"],
#         "reference_id": new_lead["reference_id"]
#     }


# # 2️⃣ Update Lead
# @router.post("/update/{lead_id}")
# async def update_lead(lead_id: str, data: LeadUpdateSchema):
#     lead = await leads_collection.find_one({"lead_id": lead_id})

#     if not lead:
#         raise HTTPException(status_code=404, detail="Lead not found")

#     update_data = {
#         "trip_details": data.dict(exclude_unset=True),
#         "updated_at": datetime.utcnow(),
#         "status": "updated"
#     }

#     await leads_collection.update_one(
#         {"lead_id": lead_id},
#         {"$set": update_data}
#     )

#     return {"success": True}


# # 3️⃣ Submit Inquiry
# @router.post("/submit/{lead_id}")
# async def submit_lead(lead_id: str, data: LeadSubmitSchema):
#     if not data.consent:
#         raise HTTPException(status_code=400, detail="Consent required")

#     result = await leads_collection.update_one(
#         {"lead_id": lead_id},
#         {
#             "$set": {
#                 "submitted": True,
#                 "status": "submitted",
#                 "updated_at": datetime.utcnow()
#             }
#         }
#     )

#     if result.modified_count == 0:
#         raise HTTPException(status_code=404, detail="Lead not found")

#     return {"success": True}


from fastapi import APIRouter, HTTPException
from app.database import get_collection
from app.schemas.lead_schema import LeadInitSchema
from datetime import datetime
import uuid

router = APIRouter(prefix="/api/leads", tags=["Leads"])
leads_collection = get_collection("leads")


# 1️⃣ Initialize Lead
@router.post("/init")
async def init_lead(data: LeadInitSchema):
    lead_id = str(uuid.uuid4())

    new_lead = {
        "lead_id": lead_id,
        "full_name": data.full_name,
        "email": data.email,
        "phone": data.phone,
        "trip_details": {},
        "submitted": False,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    }

    await leads_collection.insert_one(new_lead)

    return {
        "lead_id": lead_id
    }


# 2️⃣ PATCH Lead (Frontend expects this)
@router.patch("/{lead_id}")
async def patch_lead(lead_id: str, data: dict):
    lead = await leads_collection.find_one({"lead_id": lead_id})

    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")

    # Merge into trip_details
    await leads_collection.update_one(
        {"lead_id": lead_id},
        {
            "$set": {
                **{f"trip_details.{k}": v for k, v in data.items()},
                "updated_at": datetime.utcnow()
            }
        }
    )

    return {"success": True}


# 3️⃣ Submit Lead
@router.post("/{lead_id}/submit")
async def submit_lead(lead_id: str, data: dict):

    lead = await leads_collection.find_one({"lead_id": lead_id})
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")

    await leads_collection.update_one(
        {"lead_id": lead_id},
        {
            "$set": {
                "submitted": True,
                "consent_data": data,
                "updated_at": datetime.utcnow()
            }
        }
    )

    return {"success": True}