"""Genera datos sintéticos de reseñas y specs de productos **tecnológicos**.
Campos: id, brand, model, category, price_usd, rating (1-5), text, date, source.
"""
from datetime import datetime, timedelta
import random

CATEGORIES = ["Smartphone", "Laptop", "Headphones", "Monitor", "Keyboard","Tablet","Smartwatch","SmartTV","SmartSpeaker","SmartHome","SmartLight","SmartLock","SmartThermostat","SmartCamera","SmartDoorbell","SmartSecurity","SmartLock","SmartThermostat","SmartCamera","SmartDoorbell","SmartSecurity"]
BRANDS = ["Apple", "Samsung", "Google", "Microsoft", "Lenovo", "Dell", "HP", "Asus", "Acer", "Lenovo", "Razer", "Logitech", "Corsair", "SteelSeries", "HyperX","Nintendo","Sony","Microsoft","Nvidia","AMD","Intel","Samsung","LG","Toshiba","Panasonic","Philips","Bose","JBL","Beats","Sennheiser","Sony","Samsung","LG","Toshiba","Panasonic","Philips","Bose","JBL","Beats","Sennheiser"]
POSITIVE = [
"Excelente batería y buen rendimiento",
"Pantalla nítida y colores vibrantes",
"El sonido es muy bueno y la batería dura mucho",
"El rendimiento es muy bueno y la batería dura mucho",
"El software es muy bueno y la batería dura mucho",
"El hardware es muy bueno y la batería dura mucho",
"El diseño es muy bueno y la batería dura mucho",
"El precio es muy bueno y la batería dura mucho",
"El rendimiento es muy bueno y la batería dura mucho",
"Relación precio calidad muy buena",
]

NEGATIVE = [
"Se calienta y la batería dura poco",
"Construcción frágil, cruje al presionar",
"La pantalla es muy brillante y no es muy buena para la vista",
"El sonido es muy bajo y no es muy bueno",
"El rendimiento es muy bajo y no es muy bueno",
"El software tiene bugs frecuentes",
]

def generate(n: int):
    rows = []
    base = datetime.utcnow()
    for i in range(n):
        category = random.choice(CATEGORIES)
        brand = random.choice(BRANDS)
        model = f"{brand} {category[:2]}-{random.randint(10,99)}"
        price = random.choice([99, 149, 199, 299, 399, 499, 699, 999])
        rating = random.randint(1, 5)
        text = random.choice(POSITIVE if rating >= 4 else NEGATIVE)
        date = base - timedelta(days=random.randint(0, 240))
        rows.append(
        {
        "id": i,
        "brand": brand,
        "model": model,
        "category": category,
        "price_usd": price,
        "rating": rating,
        "text": text,
        "date": date.strftime("%Y-%m-%d"),
        "source": "dummy",
        }
        )
    return rows