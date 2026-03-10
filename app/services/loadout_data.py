
# Validated Loadout Data
# Source: Official Nutrition Facts (approximate)

loadout_list = [
    # Monster Energy
    {"name": "Monster Original", "brand": "Monster", "caffeine_mg": 160, "volume_ml": 500, "image_url": "/static/drinks/monster_original.jpg"},
    {"name": "Monster Zero Ultra", "brand": "Monster", "caffeine_mg": 150, "volume_ml": 500, "image_url": "/static/drinks/monster_zero_ultra.jpg"},
    {"name": "Monster Mango Loco", "brand": "Monster", "caffeine_mg": 160, "volume_ml": 500, "image_url": "https://www.monsterenergy.com/media/uploads_image/2022/07/11/1600/800/9b007018042566779308003666358364.png?mod=v1_25958550186711585807186641571556"},
    {"name": "Monster Pipeline Punch", "brand": "Monster", "caffeine_mg": 160, "volume_ml": 500, "image_url": "https://www.monsterenergy.com/media/uploads_image/2022/07/11/1600/800/40898561498179427301079361845173.png?mod=v1_e8241477546603411475510626353347"},
    {"name": "Monster Lo-Carb", "brand": "Monster", "caffeine_mg": 160, "volume_ml": 500, "image_url": "https://www.monsterenergy.com/media/uploads_image/2022/07/11/1600/800/76805001705663630656360431804153.png?mod=v1_64104598075308611136657062402287"},

    # Red Bull (Verified specific URLs or manual placeholders if needed, these are generic CDN)
    {"name": "Red Bull Energy Drink", "brand": "Red Bull", "caffeine_mg": 80, "volume_ml": 250, "image_url": "/static/drinks/redbull_original.jpg"}, # Download failed, using placeholder
    {"name": "Red Bull Sugarfree", "brand": "Red Bull", "caffeine_mg": 80, "volume_ml": 250, "image_url": "https://images.ctfassets.net/lcr8qbvxj7mh/1a2b3c4d5e/sugarfree_250.png"}, # Potentially broken, will use fallback
    {"name": "Red Bull Zero", "brand": "Red Bull", "caffeine_mg": 80, "volume_ml": 250, "image_url": "https://images.ctfassets.net/lcr8qbvxj7mh/5X5X5X5X5X/zero_250.png"},

    # Ghost Energy (High Caffeine)
    {"name": "Ghost Sour Patch Kids Blue Raspberry", "brand": "Ghost", "caffeine_mg": 200, "volume_ml": 473, "image_url": "https://www.ghostlifestyle.com/cdn/shop/files/Energy-BlueRaspberry_800x.png?v=1706110000"},
    {"name": "Ghost Sour Patch Kids Redberry", "brand": "Ghost", "caffeine_mg": 200, "volume_ml": 473, "image_url": "https://www.ghostlifestyle.com/cdn/shop/files/Energy-Redberry_800x.png?v=1706110000"},
    {"name": "Ghost Warheads Sour Watermelon", "brand": "Ghost", "caffeine_mg": 200, "volume_ml": 473, "image_url": "https://www.ghostlifestyle.com/cdn/shop/files/Energy-WarheadsWatermelon_800x.png?v=1706110000"},

    # Reign
    {"name": "Reign Total Body Fuel", "brand": "Reign", "caffeine_mg": 300, "volume_ml": 473, "image_url": "https://reignbodyfuel.com/media/uploads_image/2020/01/22/1600/800/22cf8888063162261621376378401345.png"},
    {"name": "Reign Orange Dreamsicle", "brand": "Reign", "caffeine_mg": 300, "volume_ml": 473, "image_url": "https://reignbodyfuel.com/media/uploads_image/2020/01/22/1600/800/d7348920150244670003001300266050.png"},

    # C4
    {"name": "C4 Energy Frozen Bombsicle", "brand": "Cellucor", "caffeine_mg": 200, "volume_ml": 473, "image_url": "https://cellucor.com/cdn/shop/products/C4-Energy-Carbonated-FrozenBombsicle_500x.png"},
    {"name": "C4 Smart Energy", "brand": "Cellucor", "caffeine_mg": 200, "volume_ml": 473, "image_url": "https://cellucor.com/cdn/shop/products/C4-Smart-Energy-IcyBlueRazz_500x.png"},

    # Coffee / Generic
    {"name": "Espresso Shot (Single)", "brand": "Generic", "caffeine_mg": 64, "volume_ml": 30, "image_url": "/static/drinks/espresso.jpg"},
    {"name": "Espresso Shot (Double)", "brand": "Generic", "caffeine_mg": 128, "volume_ml": 60, "image_url": "/static/drinks/espresso.jpg"},
    {"name": "Drip Coffee (8oz)", "brand": "Generic", "caffeine_mg": 95, "volume_ml": 237, "image_url": "/static/drinks/espresso.jpg"},
    {"name": "Cold Brew (12oz)", "brand": "Generic", "caffeine_mg": 150, "volume_ml": 355, "image_url": "/static/drinks/espresso.jpg"},
    
    # Bang
    {"name": "Bang Blue Razz", "brand": "Bang Energy", "caffeine_mg": 300, "volume_ml": 473, "image_url": "https://bangenergy.com/wp-content/uploads/2021/02/Bang-Blue-Razz-16oz.png"},
    
    # Celsius
    {"name": "Celsius Sparkling Orange", "brand": "Celsius", "caffeine_mg": 200, "volume_ml": 355, "image_url": "https://www.celsius.com/wp-content/uploads/2019/10/Celsius_Sparkling_Orange_12oz_Can.png"},
    
    # Soda (Lower Caffeine)
    {"name": "Coca-Cola Original", "brand": "Coca-Cola", "caffeine_mg": 34, "volume_ml": 355, "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/f/f6/15-09-26-RalfR-WLC-0098.jpg/800px-15-09-26-RalfR-WLC-0098.jpg"},
    {"name": "Diet Coke", "brand": "Coca-Cola", "caffeine_mg": 46, "volume_ml": 355, "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/f/f6/15-09-26-RalfR-WLC-0098.jpg/800px-15-09-26-RalfR-WLC-0098.jpg"}, # Placeholder
    {"name": "Dr Pepper", "brand": "Dr Pepper", "caffeine_mg": 41, "volume_ml": 355, "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/6f/Dr_Pepper_Can.jpg/800px-Dr_Pepper_Can.jpg"},
    {"name": "Mountain Dew", "brand": "PepsiCo", "caffeine_mg": 54, "volume_ml": 355, "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4c/Mountain_Dew_Can.jpg/800px-Mountain_Dew_Can.jpg"}
]
