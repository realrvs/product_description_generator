import ollama
from typing import List, Optional
import json
from config import Config

class DescriptionGenerator:
    def __init__(self):
        self.model = Config.OLLAMA_MODEL
        self.temperature = Config.TEMPERATURE
    
    def generate_description(self, 
                            product_name: str, 
                            features: List[str],
                            style: str = "professional",
                            target_audience: str = "general",
                            additional_context: Optional[str] = None) -> str:
        
        prompt = self._build_prompt(
            product_name, features, style, target_audience, additional_context
        )
        
        try:
            response = ollama.chat(
                model=self.model,
                messages=[{
                    "role": "user",
                    "content": prompt
                }],
                options={
                    "temperature": self.temperature,
                    "num_predict": Config.MAX_DESCRIPTION_LENGTH
                }
            )
            
            description = response["message"]["content"].strip()
            return self._clean_description(description)
            
        except Exception as e:
            return f"Error generating description: {str(e)}"
    
    def _build_prompt(self, product_name: str, features: List[str], 
                     style: str, target_audience: str, context: Optional[str]) -> str:
        
        features_text = "\n".join([f"- {f}" for f in features])
        
        style_guidelines = {
            "professional": "Use formal, business-like language. Focus on specifications and features.",
            "casual": "Use friendly, conversational language. Be engaging and approachable.",
            "luxury": "Use sophisticated, elegant language. Emphasize quality and exclusivity.",
            "tech": "Use modern, technical language. Highlight innovation and capabilities."
        }
        
        prompt = f"""Generate a compelling product description.

Product Name: {product_name}

Key Features:
{features_text}

Target Audience: {target_audience}
Style: {style} - {style_guidelines.get(style, style_guidelines['professional'])}

Requirements:
- Length: 50-150 words
- Include all key features naturally
- Highlight benefits, not just features
- End with a call to action

{"Additional Context: " + context if context else ""}

Description:"""

        return prompt
    
    def _clean_description(self, description: str) -> str:
        description = description.strip()
        description = ' '.join(description.split())
        
        if not description.endswith(('.', '!', '?')):
            description += '.'
            
        return description
    
    def generate_multiple_variants(self, product_name: str, features: List[str], 
                                  num_variants: int = 2) -> List[str]:
        variants = []
        styles = ["professional", "casual", "luxury", "tech"]
        
        for i in range(num_variants):
            style = styles[i % len(styles)]
            description = self.generate_description(
                product_name, features, style=style
            )
            variants.append(description)
        
        return variants
    
    def generate_seo_description(self, product_name: str, features: List[str]) -> str:
        prompt = f"""Create an SEO-optimized meta description.

Product: {product_name}
Features: {', '.join(features)}

Requirements:
- Length: 150-160 characters
- Include primary keyword: {product_name}
- Include secondary keywords from features
- Compelling call to action

Meta Description:"""
        
        try:
            response = ollama.chat(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                options={"temperature": 0.5, "num_predict": 160}
            )
            return response["message"]["content"].strip()
        except Exception as e:
            return f"Error: {str(e)}"