import csv
import random
import os
from faker import Faker

# Nastavení generátoru
fake = Faker()
num_orders = 10000

# Cesta k uložení souboru (do naší složky data)
output_path = os.path.join("..", "data", "raw_orders.csv")
# Pokud skript spouštíš z hlavní složky, použijeme tuto cestu:
output_path = "data/raw_orders.csv" 

print("Zahajuji generování dat...")

with open(output_path, mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    # Hlavička tabulky
    writer.writerow(["order_id", "date", "customer_name", "country", "revenue", "cost", "discount"])
    
    for i in range(num_orders):
        order_id = f"TX-{1000 + i}"
        date = fake.date_between(start_date='-1y', end_date='today')
        customer_name = fake.name()
        country = random.choice(["Czech Republic", "Slovakia", "Germany", "Austria"])
        
        # Byznys logika: Hrubá tržba a fixní nákupní cena (60 % z tržby)
        revenue = random.randint(50, 500)
        cost = round(revenue * 0.60, 2)
        
        # Generování slev (náš budoucí problém - 50% sleva znamená čistou ztrátu)
        discount = random.choice([0, 0, 5, 10, 20, 50]) 
        
        # Úmyslný datový defekt pro tvé portfolio (vložíme text místo čísla)
        if i % 250 == 0:  # Zhruba u 40 objednávek se stane chyba
            discount = "TEN_PERCENT"
            
        writer.writerow([order_id, date, customer_name, country, revenue, cost, discount])

print(f"Hotovo! Vygenerováno {num_orders} řádků a uloženo do {output_path}.")