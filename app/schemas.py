from datetime import date, datetime
from typing import Optional
from enum import Enum

from pydantic import BaseModel


class ApplicationStatus(str, Enum):
    WISHLIST = "WISHLIST"
    APPLIED = "APPLIED"
    INTERVIEW = "INTERVIEW"
    OFFER = "OFFER"
    REJECTED = "REJECTED"


class ApplicationCreate(BaseModel):
    company: str
    role_title: str
    status: ApplicationStatus = ApplicationStatus.APPLIED
    applied_date: Optional[date] = None
    notes: Optional[str] = None

class ApplicationUpdate(BaseModel):
    company: str | None = None
    role_title: str | None = None
    status: ApplicationStatus | None = None
    applied_date: date | None = None
    notes: str | None = None



# This is the response model FastAPI returns (what your error complained about)
class ApplicationOut(ApplicationCreate):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
