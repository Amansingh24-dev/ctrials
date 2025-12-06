# backend/app/services/matching_engine.py
from typing import Dict, List, Tuple
from app.services.nlp_engine import nlp_engine
import logging
import re

logger = logging.getLogger(__name__)

class MatchingEngine:
    def __init__(self):
        self.semantic_threshold = 0.6
    
    def check_eligibility(
        self,
        patient_data: Dict,
        trial_data: Dict
    ) -> Dict:
        """
        Main eligibility checking logic
        Returns: {
            overall_score: float (0-1),
            confidence_score: float (0-100),
            status: str (eligible, not_eligible, unknown),
            matched_criteria: list,
            excluded_criteria: list,
            evidence: dict
        }
        """
        
        # Extract patient and trial information
        patient_text = self._format_patient_text(patient_data)
        trial_inclusion = trial_data.get("inclusion_criteria", [])
        trial_exclusion = trial_data.get("exclusion_criteria", [])
        
        # Check inclusion criteria
        inclusion_matches = self._match_criteria(patient_text, trial_inclusion, "inclusion")
        inclusion_score = sum([m["score"] for m in inclusion_matches]) / len(inclusion_matches) if inclusion_matches else 0
        
        # Check exclusion criteria
        exclusion_matches = self._match_criteria(patient_text, trial_exclusion, "exclusion")
        exclusion_score = sum([m["score"] for m in exclusion_matches]) / len(exclusion_matches) if exclusion_matches else 0
        
        # Calculate overall score
        overall_score = (inclusion_score * 0.7) - (exclusion_score * 0.3)
        overall_score = max(0, min(1, overall_score))  # Clamp to 0-1
        
        # Determine status
        if overall_score >= 0.8:
            status = "eligible"
        elif overall_score <= 0.3:
            status = "not_eligible"
        else:
            status = "unknown"
        
        # Calculate confidence
        confidence = self._calculate_confidence(inclusion_matches, exclusion_matches)
        
        return {
            "overall_score": float(overall_score),
            "confidence_score": float(confidence),
            "status": status,
            "matched_criteria": inclusion_matches,
            "excluded_criteria": exclusion_matches,
            "evidence": self._extract_evidence(inclusion_matches, exclusion_matches),
            "patient_summary": self._summarize_patient(patient_data),
            "trial_summary": self._summarize_trial(trial_data)
        }
    
    def _format_patient_text(self, patient_data: Dict) -> str:
        """Format patient data into text for matching"""
        parts = []
        if patient_data.get("age"):
            parts.append(f"Age: {patient_data['age']}")
        if patient_data.get("gender"):
            parts.append(f"Gender: {patient_data['gender']}")
        if patient_data.get("conditions"):
            parts.append(f"Conditions: {', '.join(patient_data['conditions'])}")
        if patient_data.get("medications"):
            parts.append(f"Medications: {', '.join(patient_data['medications'])}")
        if patient_data.get("lab_values"):
            parts.append(f"Lab values: {patient_data['lab_values']}")
        
        return " ".join(parts)
    
    def _match_criteria(self, patient_text: str, criteria: List[str], criteria_type: str) -> List[Dict]:
        """Match patient against criteria using semantic similarity"""
        matches = []
        
        for criterion in criteria:
            if not criterion.strip():
                continue
            
            # Compute semantic similarity
            similarity = nlp_engine.compute_similarity(patient_text, criterion)
            
            # Check for keyword matches
            keyword_score = self._keyword_match_score(patient_text, criterion)
            
            # Combined score
            combined_score = (similarity * 0.6) + (keyword_score * 0.4)
            
            if combined_score >= self.semantic_threshold:
                matches.append({
                    "criterion": criterion,
                    "score": combined_score,
                    "type": criteria_type,
                    "semantic_score": similarity,
                    "keyword_score": keyword_score
                })
        
        return matches
    
    def _keyword_match_score(self, text: str, criterion: str) -> float:
        """Calculate keyword match score"""
        text_lower = text.lower()
        criterion_lower = criterion.lower()
        
        keywords = [word for word in criterion_lower.split() if len(word) > 3]
        matched = sum(1 for kw in keywords if kw in text_lower)
        
        return matched / len(keywords) if keywords else 0
    
    def _calculate_confidence(self, inclusion_matches: List, exclusion_matches: List) -> float:
        """Calculate confidence score (0-100)"""
        # Confidence based on number and quality of matches
        inclusion_count = len(inclusion_matches)
        exclusion_count = len(exclusion_matches)
        
        inclusion_quality = sum([m["score"] for m in inclusion_matches]) / len(inclusion_matches) if inclusion_matches else 0
        exclusion_quality = sum([m["score"] for m in exclusion_matches]) / len(exclusion_matches) if exclusion_matches else 0
        
        confidence = (inclusion_count * 5) + (inclusion_quality * 50) - (exclusion_count * 3) - (exclusion_quality * 20)
        confidence = max(10, min(100, confidence))  # Clamp to 10-100
        
        return float(confidence)
    
    def _extract_evidence(self, inclusion_matches: List, exclusion_matches: List) -> Dict:
        """Extract evidence supporting the decision"""
        return {
            "inclusion_evidence": [
                {
                    "criterion": m["criterion"],
                    "match_score": m["score"],
                    "type": "inclusion"
                }
                for m in inclusion_matches[:5]  # Top 5
            ],
            "exclusion_evidence": [
                {
                    "criterion": m["criterion"],
                    "match_score": m["score"],
                    "type": "exclusion"
                }
                for m in exclusion_matches[:5]
            ]
        }
    
    def _summarize_patient(self, patient_data: Dict) -> str:
        """Create patient summary"""
        summary = f"Patient {patient_data.get('name', 'Unknown')}, "
        summary += f"Age {patient_data.get('age', 'N/A')}, "
        summary += f"{patient_data.get('gender', 'N/A')}"
        return summary
    
    def _summarize_trial(self, trial_data: Dict) -> str:
        """Create trial summary"""
        return f"Trial {trial_data.get('trial_id', 'Unknown')}: {trial_data.get('title', '')}"

matching_engine = MatchingEngine()
