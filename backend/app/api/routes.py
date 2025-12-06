# app/api/routes.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models import Patient, Trial, EligibilityCheck
from app.schemas import PatientResponse, TrialResponse, EligibilityCheckResponse
from app.api.auth import get_current_user
from app.models import User

router = APIRouter(prefix="/api", tags=["core"])


# -------------------------------------------------------------------
# Patients
# -------------------------------------------------------------------

@router.get("/patients", response_model=List[PatientResponse])
def list_patients(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    patients = db.query(Patient).filter(Patient.user_id == current_user.id).all()
    return patients


@router.get("/patients/{patient_id}", response_model=PatientResponse)
def get_patient(
    patient_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    patient = (
        db.query(Patient)
        .filter(Patient.id == patient_id, Patient.user_id == current_user.id)
        .first()
    )
    if not patient:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Patient not found")
    return patient


# -------------------------------------------------------------------
# Trials
# -------------------------------------------------------------------

@router.get("/trials", response_model=List[TrialResponse])
def list_trials(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    trials = db.query(Trial).filter(Trial.user_id == current_user.id).all()
    return trials


@router.get("/trials/{trial_id}", response_model=TrialResponse)
def get_trial(
    trial_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    trial = (
        db.query(Trial)
        .filter(Trial.id == trial_id, Trial.user_id == current_user.id)
        .first()
    )
    if not trial:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Trial not found")
    return trial


# -------------------------------------------------------------------
# Eligibility checks history
# -------------------------------------------------------------------

@router.get("/checks", response_model=List[EligibilityCheckResponse])
def list_checks(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    checks = (
        db.query(EligibilityCheck)
        .filter(EligibilityCheck.user_id == current_user.id)
        .order_by(EligibilityCheck.created_at.desc())
        .all()
    )
    return checks
