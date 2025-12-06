# backend/app/services/explainability.py
from transformers import GPT2Tokenizer, GPT2LMHeadModel
import logging
from typing import Dict, List

logger = logging.getLogger(__name__)

class ExplainabilityEngine:
    def __init__(self):
        # Use DistilGPT-2 for efficiency
        model_name = "distilgpt2"
        self.tokenizer = GPT2Tokenizer.from_pretrained(model_name)
        self.model = GPT2LMHeadModel.from_pretrained(model_name)
        self.model.eval()
    
    def generate_explanation(self, check_result: Dict) -> str:
        """Generate 5-10 line explanation of eligibility decision"""
        
        status = check_result["status"]
        confidence = check_result["confidence_score"]
        overall_score = check_result["overall_score"]
        
        included_criteria = check_result.get("matched_criteria", [])[:3]
        excluded_criteria = check_result.get("excluded_criteria", [])[:3]
        
        # Build narrative explanation
        explanation = self._build_narrative(
            status,
            confidence,
            included_criteria,
            excluded_criteria,
            check_result.get("patient_summary", ""),
            check_result.get("trial_summary", "")
        )
        
        return explanation
    
    def _build_narrative(
        self,
        status: str,
        confidence: float,
        included: List[Dict],
        excluded: List[Dict],
        patient_summary: str,
        trial_summary: str
    ) -> str:
        """Build readable explanation narrative"""
        
        lines = []
        
        # Opening statement
        if status == "eligible":
            lines.append(f"This patient appears to be ELIGIBLE for the trial with {confidence:.1f}% confidence.")
        elif status == "not_eligible":
            lines.append(f"This patient appears to be NOT ELIGIBLE for the trial with {confidence:.1f}% confidence.")
        else:
            lines.append(f"Eligibility is UNCERTAIN for this trial with {confidence:.1f}% confidence.")
        
        # Patient summary
        lines.append(f"Patient profile: {patient_summary[:80]}.")
        
        # Trial summary
        lines.append(f"Trial: {trial_summary[:100]}.")
        
        # Matching criteria
        if included:
            matching_text = "Matches: "
            for criterion in included[:2]:
                matching_text += f"{criterion['criterion'][:60]}; "
            lines.append(matching_text)
        
        # Excluding criteria
        if excluded:
            excluding_text = "Concerns: "
            for criterion in excluded[:2]:
                excluding_text += f"{criterion['criterion'][:60]}; "
            lines.append(excluding_text)
        
        # Recommendation
        if status == "eligible":
            lines.append("Recommendation: Proceed with full manual review for final confirmation.")
        else:
            lines.append("Recommendation: Review automated matches before contacting patient.")
        
        return "\n".join(lines)
    
    def score_explanation(self, explanation: str, check_result: Dict) -> float:
        """Score explanation quality (0-1)"""
        # Simple heuristic: longer, more detailed explanations are better
        word_count = len(explanation.split())
        relevance = min(1.0, word_count / 100)
        return float(relevance)

explainability_engine = ExplainabilityEngine()
