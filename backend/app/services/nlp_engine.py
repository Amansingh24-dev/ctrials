# backend/app/services/nlp_engine.py
from transformers import AutoTokenizer, AutoModelForTokenClassification
from sentence_transformers import SentenceTransformer, util
import torch
import logging
from typing import Dict, List, Tuple

logger = logging.getLogger(__name__)

class NLPEngine:
    def __init__(self):
        # Initialize BioBERT NER model
        self.ner_model_name = "dmis-lab/biobert-base-cased-v1.1"
        self.ner_tokenizer = AutoTokenizer.from_pretrained(self.ner_model_name)
        self.ner_model = AutoModelForTokenClassification.from_pretrained(self.ner_model_name)
        
        # Initialize sentence embeddings
        self.embedding_model_name = "sentence-transformers/all-MiniLM-L6-v2"
        self.embedding_model = SentenceTransformer(self.embedding_model_name)
        
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.ner_model.to(self.device)
        
        # NER tags
        self.id2label = {
            0: "O",
            1: "B-Gene",
            2: "I-Gene",
            3: "B-Disease",
            4: "I-Disease",
            5: "B-Drug",
            6: "I-Drug",
        }
    
    def extract_entities(self, text: str) -> Dict:
        """Extract clinical entities using BioBERT"""
        try:
            # Tokenize
            inputs = self.ner_tokenizer(
                text,
                truncation=True,
                max_length=512,
                return_tensors="pt"
            ).to(self.device)
            
            # Get predictions
            with torch.no_grad():
                outputs = self.ner_model(**inputs)
                predictions = outputs.logits.argmax(dim=2)
            
            # Map predictions to labels
            tokens = self.ner_tokenizer.convert_ids_to_tokens(inputs["input_ids"])
            predictions = predictions.cpu().numpy()
            
            entities = {
                "medications": [],
                "conditions": [],
                "genes": [],
                "other": []
            }
            
            for token, pred in zip(tokens, predictions):
                label = self.id2label.get(pred, "O")
                if "Drug" in label:
                    entities["medications"].append(token)
                elif "Disease" in label:
                    entities["conditions"].append(token)
                elif "Gene" in label:
                    entities["genes"].append(token)
            
            # Clean up tokens
            for key in entities:
                entities[key] = list(set(entities[key]))
            
            return entities
        except Exception as e:
            logger.error(f"NER extraction failed: {e}")
            return {"medications": [], "conditions": [], "genes": [], "other": []}
    
    def compute_embeddings(self, texts: List[str]) -> torch.Tensor:
        """Compute sentence embeddings"""
        embeddings = self.embedding_model.encode(texts, convert_to_tensor=True)
        return embeddings
    
    def compute_similarity(self, text1: str, text2: str) -> float:
        """Compute semantic similarity between two texts (0-1)"""
        embeddings = self.embedding_model.encode([text1, text2], convert_to_tensor=True)
        similarity = util.pytorch_cos_sim(embeddings, embeddings)
        return float(similarity.item())
    
    def batch_similarity(self, query_text: str, candidate_texts: List[str]) -> List[float]:
        """Compute similarity between query and multiple candidates"""
        query_embedding = self.embedding_model.encode(query_text, convert_to_tensor=True)
        candidate_embeddings = self.embedding_model.encode(candidate_texts, convert_to_tensor=True)
        
        similarities = util.pytorch_cos_sim(query_embedding, candidate_embeddings)
        return [float(s.item()) for s in similarities]
    
    def normalize_medical_text(self, text: str) -> str:
        """Normalize medical text for processing"""
        # Remove special characters, normalize case
        text = text.lower()
        text = text.replace("&", "and")
        return text

nlp_engine = NLPEngine()
