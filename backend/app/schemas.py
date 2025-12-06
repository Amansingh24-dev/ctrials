# app/schemas.py
from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List, Dict
from datetime import datetime

class PatientBase(BaseModel):
    mrn: str
    name: Optional[str] = None
    age: Optional[int] = None
    gender: Optional[str] = None

class PatientCreate(PatientBase):
    user_id: int

class PatientResponse(PatientBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

class TrialBase(BaseModel):
    trial_id: str
    title: str
    condition: Optional[str] = None
    phase: Optional[str] = None

class TrialCreate(TrialBase):
    user_id: int
    inclusion_criteria: Optional[List[str]] = None
    exclusion_criteria: Optional[List[str]] = None

class TrialResponse(TrialBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

class EligibilityCheckResponse(BaseModel):
    check_id: int
    overall_score: float = Field(..., ge=0, le=1)
    confidence_score: float = Field(..., ge=0, le=100)
    status: str  # eligible, not_eligible, unknown
    explanation: str
    evidence: Dict
    created_at: datetime

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    name: str
    hospital_name: Optional[str] = None

class UserResponse(BaseModel):
    id: int
    email: str
    name: str
    hospital_name: Optional[str] = None

    class Config:
        from_attributes = True
