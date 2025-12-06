# backend/app/api/eligibility.py
from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.document_parser import DocumentParser
from app.services.matching_engine import matching_engine
from app.services.explainability import explainability_engine
from app.models import EligibilityCheck, Patient, Trial, AuditLog
import os
import tempfile
from typing import Optional

router = APIRouter(prefix="/api/eligibility", tags=["eligibility"])

parser = DocumentParser()

@router.post("/check")
async def check_eligibility(
    patient_pdf: UploadFile = File(...),
    trial_pdf: UploadFile = File(...),
    user_id: int = ...,
    db: Session = Depends(get_db)
):
    """
    Check eligibility between patient and trial PDFs
    """
    try:
        # Save uploaded files temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as patient_file:
            content = await patient_pdf.read()
            patient_file.write(content)
            patient_path = patient_file.name
        
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as trial_file:
            content = await trial_pdf.read()
            trial_file.write(content)
            trial_path = trial_file.name
        
        # Extract data
        patient_text = parser.extract_text_from_pdf(patient_path)
        trial_text = parser.extract_text_from_pdf(trial_path)
        
        patient_data = parser.extract_patient_data(patient_text)
        trial_data = parser.extract_trial_data(trial_text)
        
        # Save to database
        patient = Patient(
            user_id=user_id,
            mrn=patient_data.get("mrn", "N/A"),
            name=patient_data.get("name"),
            age=patient_data.get("age"),
            gender=patient_data.get("gender"),
            medications=patient_data.get("medications"),
            medical_history=patient_data.get("conditions")
        )
        db.add(patient)
        db.commit()
        
        trial = Trial(
            user_id=user_id,
            trial_id=trial_data.get("trial_id", "N/A"),
            title=trial_data.get("title"),
            condition=trial_data.get("condition"),
            phase=trial_data.get("phase"),
            inclusion_criteria=trial_data.get("inclusion_criteria"),
            exclusion_criteria=trial_data.get("exclusion_criteria")
        )
        db.add(trial)
        db.commit()
        
        # Check eligibility
        check_result = matching_engine.check_eligibility(patient_data, trial_data)
        
        # Generate explanation
        explanation = explainability_engine.generate_explanation(check_result)
        
        # Save result
        eligibility_check = EligibilityCheck(
            user_id=user_id,
            patient_id=patient.id,
            trial_id=trial.id,
            overall_score=check_result["overall_score"],
            confidence_score=check_result["confidence_score"],
            explanation=explanation,
            matched_criteria={"data": [m["criterion"] for m in check_result["matched_criteria"]]},
            excluded_criteria={"data": [m["criterion"] for m in check_result["excluded_criteria"]]},
            evidence=check_result["evidence"],
            status=check_result["status"]
        )
        db.add(eligibility_check)
        db.commit()
        
        # Clean up temp files
        os.unlink(patient_path)
        os.unlink(trial_path)
        
        return {
            "check_id": eligibility_check.id,
            "patient_id": patient.id,
            "trial_id": trial.id,
            "overall_score": check_result["overall_score"],
            "confidence_score": check_result["confidence_score"],
            "status": check_result["status"],
            "explanation": explanation,
            "evidence": check_result["evidence"]
        }
    
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/history/{user_id}")
async def get_check_history(
    user_id: int,
    db: Session = Depends(get_db)
):
    """Retrieve eligibility check history"""
    checks = db.query(EligibilityCheck).filter(EligibilityCheck.user_id == user_id).all()
    return [
        {
            "id": c.id,
            "status": c.status,
            "confidence": c.confidence_score,
            "created_at": c.created_at
        }
        for c in checks
    ]
