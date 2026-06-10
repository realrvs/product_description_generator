from extractor import FeatureExtractor
from generator import DescriptionGenerator
from typing import Dict, Any
import json

class ProductDescriptionGenerator:
    def __init__(self):
        self.extractor = FeatureExtractor()
        self.generator = DescriptionGenerator()
    
    def generate(self, 
                product_title: str, 
                product_description: str = "",
                style: str = "professional",
                target_audience: str = "general",
                num_variants: int = 1,
                seo: bool = False) -> Dict[str, Any]:
        
        print("📊 Extracting key features with KeyBERT...")
        features = self.extractor.extract_with_context(
            product_title, product_description
        )
        
        print(f"✅ Extracted {len(features)} features: {', '.join(features)}")
        
        categorized = self.extractor.categorize_features(features)
        
        print("🤖 Generating description with Llama 3...")
        
        result = {
            "product_name": product_title,
            "extracted_features": features,
            "categorized_features": categorized,
            "generated_descriptions": []
        }
        
        if num_variants > 1:
            descriptions = self.generator.generate_multiple_variants(
                product_title, features, num_variants
            )
            result["generated_descriptions"] = descriptions
        else:
            description = self.generator.generate_description(
                product_title, features, style, target_audience
            )
            result["generated_descriptions"] = [description]
        
        if seo:
            result["seo_description"] = self.generator.generate_seo_description(
                product_title, features
            )
        
        return result
    
    def save_result(self, result: Dict[str, Any], filename: str = "output.json"):
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        print(f"💾 Result saved to {filename}")

if __name__ == "__main__":
    generator = ProductDescriptionGenerator()
    
    # Пример использования
    product_title = "UltraThin Laptop Stand"
    product_desc = "Portable aluminum laptop stand with 6 height adjustments. Ergonomic design for better posture. Fits all laptops 10-15.6 inches."
    
    result = generator.generate(
        product_title=product_title,
        product_description=product_desc,
        style="professional",
        target_audience="remote workers and digital nomads",
        num_variants=2,
        seo=True
    )
    
    print("\n" + "="*50)
    print(f"📝 Product: {result['product_name']}")
    print(f"\n🔑 Extracted Features: {', '.join(result['extracted_features'])}")
    print(f"\n📚 Categorized Features: {json.dumps(result['categorized_features'], indent=2)}")
    print(f"\n✨ Generated Descriptions:")
    for i, desc in enumerate(result['generated_descriptions'], 1):
        print(f"\n--- Variant {i} ---\n{desc}")
    if result.get('seo_description'):
        print(f"\n🔍 SEO Description: {result['seo_description']}")