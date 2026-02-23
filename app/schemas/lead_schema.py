from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional
from datetime import date

class LeadInitSchema(BaseModel):
    full_name: str = Field(..., min_length=2)
    email: EmailStr
    phone: str

class LeadUpdateSchema(BaseModel):
    trip_type: Optional[str] = None
    destinations: Optional[List[str]] = []
    travel_start_date: Optional[date] = None
    travel_end_date: Optional[date] = None
    adults: Optional[int] = None
    children: Optional[int] = None
    style: Optional[str] = None
    special_request: Optional[str] = None

class LeadSubmitSchema(BaseModel):
    consent: bool