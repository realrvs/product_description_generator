from keybert import KeyBERT
from sentence_transformers import SentenceTransformer
from typing import List, Dict
import re
from config import Config

class FeatureExtractor:
    def __init__(self):
        self.model = SentenceTransformer(Config.KEYBERT_MODEL)
        self.kw_model = KeyBERT(model=self.model)
    
    def extract_features(self, text: str, top_n: int = None) -> List[Dict[str, str]]:
        if top_n is None:
            top_n = Config.MAX_KEYWORDS
            
        keywords = self.kw_model.extract_keywords(
            text,
            keyphrase_ngram_range=(1, 3),
            stop_words='english',
            use_maxsum=True,
            top_n=top_n
        )
        
        features = []
        for keyword, score in keywords:
            features.append({
                "feature": keyword,
                "confidence": round(score, 3)
            })
        
        return features
    
    def extract_with_context(self, title: str, description: str = "") -> List[str]:
        full_text = f"{title} {description}".strip()
        features = self.extract_features(full_text)
        return [f["feature"] for f in features]
    
    def categorize_features(self, features: List[str]) -> Dict[str, List[str]]:
        categories = {
            "material": [],
            "size/dimensions": [],
            "color/style": [],
            "features": [],
            "benefits": []
        }
        
        for feature in features:
            feature_lower = feature.lower()
            if any(word in feature_lower for word in ["wood", "metal", "cotton", "leather", "plastic", "glass"]):
                categories["material"].append(feature)
            elif any(word in feature_lower for word in ["inch", "cm", "size", "dimension", "width", "height", "length"]):
                categories["size/dimensions"].append(feature)
            elif any(word in feature_lower for word in ["color", "black", "white", "red", "blue", "style", "design"]):
                categories["color/style"].append(feature)
            elif any(word in feature_lower for word in ["waterproof", "durable", "lightweight", "portable", "washable"]):
                categories["benefits"].append(feature)
            else:
                categories["features"].append(feature)
        
        return {k: v for k, v in categories.items() if v}