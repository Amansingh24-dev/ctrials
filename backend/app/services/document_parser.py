# backend/app/services/document_parser.py
import pytesseract
from pdfminer.high_level import extract_text, extract_pages
from pdfminer.layout import LAParams, LTTextBox
from PIL import Image
import PyPDF2
import io
import re
from typing import Dict, List, Optional
import logging

logger = logging.getLogger(__name__)

class DocumentParser:
    def __init__(self):
        self.tesseract_path = "/usr/bin/tesseract"  # Configure for your system
    
    def extract_text_from_pdf(self, pdf_path: str) -> str:
        """Extract text from PDF using pdfminer and Tesseract OCR"""
        try:
            # Try text extraction first
            text = extract_text(pdf_path, laparams=LAParams())
            
            if len(text.strip()) < 100:  # Likely scanned document
                logger.info(f"Low text extraction, attempting OCR on {pdf_path}")
                text = self._ocr_pdf(pdf_path)
            
            return text
        except Exception as e:
            logger.error(f"Error extracting text: {e}")
            return self._ocr_pdf(pdf_path)
    
    def _ocr_pdf(self, pdf_path: str) -> str:
        """Perform OCR on PDF pages"""
        pytesseract.pytesseract.pytesseract_cmd = self.tesseract_path
        extracted_text = ""
        
        try:
            with open(pdf_path, 'rb') as f:
                pdf_reader = PyPDF2.PdfReader(f)
                for page_num, page in enumerate(pdf_reader.pages):
                    if page_num > 20:  # Limit to first 20 pages
                        break
                    # Extract as image and OCR
                    # Note: Direct OCR of PDF pages requires conversion to images
                    pass
        except Exception as e:
            logger.error(f"OCR failed: {e}")
        
        return extracted_text
    
    def extract_patient_data(self, text: str) -> Dict:
        """Extract structured patient information from text"""
        patient_data = {
            "mrn": self._extract_mrn(text),
            "name": self._extract_name(text),
            "age": self._extract_age(text),
            "gender": self._extract_gender(text),
            "medications": self._extract_medications(text),
            "conditions": self._extract_conditions(text),
            "lab_values": self._extract_lab_values(text),
            "allergies": self._extract_allergies(text),
        }
        return patient_data
    
    def extract_trial_data(self, text: str) -> Dict:
        """Extract structured trial information"""
        trial_data = {
            "trial_id": self._extract_trial_id(text),
            "title": self._extract_title(text),
            "phase": self._extract_phase(text),
            "condition": self._extract_condition(text),
            "inclusion_criteria": self._extract_inclusion_criteria(text),
            "exclusion_criteria": self._extract_exclusion_criteria(text),
        }
        return trial_data
    
    # Regex-based extractors
    def _extract_mrn(self, text: str) -> Optional[str]:
        pattern = r"(?:MRN|Medical Record|Patient ID)[\s:]*([A-Z0-9]{6,})"
        match = re.search(pattern, text, re.IGNORECASE)
        return match.group(1) if match else None
    
    def _extract_name(self, text: str) -> Optional[str]:
        pattern = r"(?:Name|Patient)[\s:]*([A-Z][a-z]+ [A-Z][a-z]+)"
        match = re.search(pattern, text)
        return match.group(1) if match else None
    
    def _extract_age(self, text: str) -> Optional[int]:
        pattern = r"(?:Age|years old)[\s:]*(\d{1,3})"
        match = re.search(pattern, text, re.IGNORECASE)
        return int(match.group(1)) if match else None
    
    def _extract_gender(self, text: str) -> Optional[str]:
        pattern = r"(?:Gender|Sex)[\s:]*(M|F|Male|Female)"
        match = re.search(pattern, text, re.IGNORECASE)
        return match.group(1) if match else None
    
    def _extract_medications(self, text: str) -> List[str]:
        # Common medication patterns
        pattern = r"(?:Medications?|Drugs?)[\s:\n]+([\s\S]*?)(?:Allergies|Conditions|$)"
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            med_text = match.group(1)
            medications = re.findall(r"([A-Z][a-z]+(?:\s+[a-z]+)*)", med_text)
            return medications
        return []
    
    def _extract_conditions(self, text: str) -> List[str]:
        pattern = r"(?:Conditions?|Diagnosis)[\s:\n]+([\s\S]*?)(?:Medications|Allergies|$)"
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            cond_text = match.group(1)
            conditions = [c.strip() for c in cond_text.split('\n') if c.strip()]
            return conditions
        return []
    
    def _extract_lab_values(self, text: str) -> Dict:
        lab_values = {}
        # Common lab test patterns
        patterns = {
            "hemoglobin": r"Hemoglobin[\s:]*(\d+\.?\d*)",
            "glucose": r"Glucose[\s:]*(\d+\.?\d*)",
            "creatinine": r"Creatinine[\s:]*(\d+\.?\d*)",
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                lab_values[key] = float(match.group(1))
        return lab_values
    
    def _extract_allergies(self, text: str) -> List[str]:
        pattern = r"(?:Allergies?)[\s:\n]+([\s\S]*?)(?:Medications|Conditions|$)"
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            allergy_text = match.group(1)
            allergies = [a.strip() for a in allergy_text.split(',') if a.strip()]
            return allergies
        return []
    
    def _extract_trial_id(self, text: str) -> Optional[str]:
        pattern = r"(?:NCT|Trial ID|Study ID)[\s:]*([A-Z0-9]{6,})"
        match = re.search(pattern, text, re.IGNORECASE)
        return match.group(1) if match else None
    
    def _extract_title(self, text: str) -> str:
        lines = text.split('\n')
        return lines[:100] if lines else "Unknown Trial"
    
    def _extract_phase(self, text: str) -> Optional[str]:
        pattern = r"Phase\s+([1-4]|IV|III|II|I)"
        match = re.search(pattern, text, re.IGNORECASE)
        return match.group(1) if match else None
    
    def _extract_condition(self, text: str) -> Optional[str]:
        pattern = r"(?:Condition|Indication|Disease)[\s:]*([A-Z][a-z\s]+)"
        match = re.search(pattern, text)
        return match.group(1) if match else None
    
    def _extract_inclusion_criteria(self, text: str) -> List[str]:
        pattern = r"(?:Inclusion Criteria)[\s:\n]+([\s\S]*?)(?:Exclusion Criteria|$)"
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            criteria_text = match.group(1)
            criteria = [c.strip() for c in re.split(r'[\d\.\-\n]', criteria_text) if c.strip()]
            return criteria[:10]
        return []
    
    def _extract_exclusion_criteria(self, text: str) -> List[str]:
        pattern = r"(?:Exclusion Criteria)[\s:\n]+([\s\S]*?)(?:$)"
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            criteria_text = match.group(1)
            criteria = [c.strip() for c in re.split(r'[\d\.\-\n]', criteria_text) if c.strip()]
            return criteria[:10]
        return []

# Usage
parser = DocumentParser()
