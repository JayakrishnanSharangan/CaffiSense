from app import db
from app.services.loadout_data import loadout_list

class EnergyDrink(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    brand = db.Column(db.String(50), nullable=False)
    caffeine_mg = db.Column(db.Float, nullable=False)
    volume_ml = db.Column(db.Float, nullable=False)
    image_url = db.Column(db.String(500))

def seed_drinks():
    """Pre-populate the database with verify 'Loadout' data"""
    
    # 1. Clear existing drinks to allow fresh data
    try:
        num_deleted = db.session.query(EnergyDrink).delete()
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        print(f"Error clearing drinks: {e}")

    counts = 0
    seen_names = set()

    for p in loadout_list:
        name_str = str(p['name'])
        if name_str.lower() in seen_names:
            continue
        
        drink = EnergyDrink(
            name=name_str,
            brand=str(p['brand']),
            caffeine_mg=p['caffeine_mg'],
            volume_ml=p['volume_ml'],
            image_url=p['image_url']
        )
        db.session.add(drink)
        seen_names.add(name_str.lower())
        counts += 1
            
    db.session.commit()
    print(f"Seeded {counts} items into Loadout.")
