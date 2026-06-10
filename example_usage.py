from main import ProductDescriptionGenerator

def example_electronics():
    gen = ProductDescriptionGenerator()
    
    products = [
        {
            "title": "Noise-Cancelling Wireless Headphones",
            "description": "Premium over-ear headphones with active noise cancellation. 40-hour battery life, comfortable memory foam ear cushions, Bluetooth 5.2 connectivity."
        },
        {
            "title": "Smart Fitness Watch",
            "description": "Waterproof fitness tracker with heart rate monitor, GPS, and sleep tracking. 7-day battery life. Compatible with iOS and Android."
        }
    ]
    
    for product in products:
        print(f"\n{'='*60}")
        result = gen.generate(
            product_title=product["title"],
            product_description=product["description"],
            style="casual",
            target_audience="tech enthusiasts",
            num_variants=1,
            seo=True
        )
        
        print(f"\n✅ Generated for: {result['product_name']}")
        print(f"📝 Description: {result['generated_descriptions'][0]}")
        print(f"🔍 SEO: {result.get('seo_description', 'N/A')}")

if __name__ == "__main__":
    example_electronics()