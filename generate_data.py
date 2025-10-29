import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime

# --- Configuration ---
NUM_RECORDS = 10000
OUTPUT_FILE = 'data/raw/ecommerce_transactions.csv'
random.seed(42) # Set a seed for reproducibility

# Initialize Faker
fake = Faker()

# Define product categories for random selection
CATEGORIES = [
    'Electronics',
    'Books',
    'Apparel',
    'Home Goods',
    'Groceries',
    'Beauty',
    'Toys'
]

def generate_transaction_data(n_records):
    """Generates a list of synthetic e-commerce transaction records."""
    data = []
    
    for i in range(1, n_records + 1):
        # Generate base data
        quantity = random.randint(1, 5)
        unit_price = round(random.uniform(5.00, 500.00), 2)
        
        record = {
            'transaction_id': i,
            'customer_name': fake.name(),
            'product_category': random.choice(CATEGORIES),
            'quantity': quantity,
            'unit_price': unit_price,
            'total_price': round(quantity * unit_price * random.uniform(0.95, 1.05), 2), # Slight random total price variation
            'transaction_date': fake.date_time_between(start_date='-1y', end_date='now').strftime('%Y-%m-%d %H:%M:%S'),
            'city': fake.city(),
            'country_code': fake.country_code()
        }
        data.append(record)
    
    return pd.DataFrame(data)

# --- Execution ---
print(f"Generating {NUM_RECORDS} records...")
df = generate_transaction_data(NUM_RECORDS)

# Save the DataFrame to a CSV file
df.to_csv(OUTPUT_FILE, index=False)
print(f"Successfully generated and saved data to: {OUTPUT_FILE}")

# Display the first 5 records for verification
print("\n--- Sample Data ---")
print(df.head())