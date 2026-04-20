import csv
from pathlib import Path
from comparador.adapters.storage.sqlite.repository import SqliteProductRepository
from comparador.domain.models import ProductQuery

def update_db():
    repo = SqliteProductRepository(Path("data/comparador.db"))
    
    with open("products.csv", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = (row.get("name") or row.get("nome") or "").strip()
            if not name:
                continue
                
            category = row.get("category") or row.get("categoria") or None
            
            query = ProductQuery(
                name=name,
                reference_model=(row.get("reference_model") or row.get("modelo") or None),
                notes=(row.get("notes") or None),
                category=category
            )
            
            repo.upsert_product(query)
            print(f"Updated {name} to category {category}")

if __name__ == "__main__":
    update_db()
