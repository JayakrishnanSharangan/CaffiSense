import requests
from app.services.drink_data import EnergyDrink

def search_open_food_facts(query):
    """
    Search Open Food Facts API for energy drinks matching the query.
    Returns a list of dictionaries with drink details.
    """
    url = "https://world.openfoodfacts.org/cgi/search.pl"
    params = {
        "search_terms": query,
        "search_simple": 1,
        "action": "process",
        "json": 1,
        "page_size": 20,
        "categories_tags": "energy-drinks"
    }
    
    try:
        response = requests.get(url, params=params, timeout=5)
        response.raise_for_status()
        data = response.json()
        
        results = []
        for product in data.get('products', []):
            try:
                # Caffeine usually in 'nutriments' -> 'caffeine_100g' or similar keys
                # This is tricky as OFF data is messy. 
                # We'll look for specific keys or fallback to a default if it's clearly an energy drink but missing data?
                # Actually, better to only show ones where we can parse caffeine.
                
                nutriments = product.get('nutriments', {})
                caffeine_100g = nutriments.get('caffeine_100g')
                volume_ml = product.get('product_quantity', 0) # This is often a string, need parsing
                
                # Simplified parsing for demo strength
                if caffeine_100g:
                    image_url = product.get('image_front_url', '')
                    name = product.get('product_name', 'Unknown Drink')
                    brand = product.get('brands', 'Unknown Brand')
                    
                    results.append({
                        "name": name,
                        "brand": brand,
                        "caffeine_100g": caffeine_100g,
                        "image_url": image_url,
                        "source": "OpenFoodFacts"
                    })
            except Exception:
                continue
                
        return results
        
    except Exception as e:
        print(f"API Error: {e}")
        return []

def get_local_catalog():
    """Retrieve all drinks from local DB"""
    return EnergyDrink.query.all()
