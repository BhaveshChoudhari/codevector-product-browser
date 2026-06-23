import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)



from faker import Faker
from random import choice, uniform
from datetime import datetime, timedelta

from app.database import SessionLocal
from app.models import Product

fake = Faker()

db = SessionLocal()

categories = [
    "Electronics",
    "Books",
    "Fashion",
    "Sports",
    "Home"
]

products = []

base_time = datetime.utcnow()

BATCH_SIZE = 5000
TOTAL_RECORDS = 200000

for i in range(TOTAL_RECORDS):

    created_time = base_time - timedelta(minutes=i)

    products.append(
        Product(
            id=i + 1,
            name=fake.word() + str(i),
            category=choice(categories),
            price=round(uniform(10, 5000), 2),
            created_at=created_time,
            updated_at=created_time
        )
    )

    if len(products) >= BATCH_SIZE:
        db.bulk_save_objects(products)
        db.commit()
        products = []
        print(f"Inserted {i+1}")

if products:
    db.bulk_save_objects(products)
    db.commit()

print("Completed 200000 records")