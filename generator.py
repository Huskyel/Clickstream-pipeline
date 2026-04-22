import json
import time
import random
import logging
import os
import boto3
from datetime import datetime
from typing import List, Dict, Any
from faker import Faker
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
fake = Faker()

s3_client = boto3.client(
    's3',
    aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
    aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY'),
    region_name=os.getenv('AWS_REGION')
)
s3_client = boto3.client('s3', region_name='eu-central-1')
BUCKET_NAME = 'mateu-kazie-ecommerce-data' 

def generate_event() -> Dict[str, Any]:
    actions = ['page_view', 'add_to_cart', 'purchase']
    return {
        "event_id": fake.uuid4(),
        "timestamp": datetime.now().isoformat(),
        "ip_address": fake.ipv4(),
        "user_id": random.randint(1, 1000),
        "action": random.choice(actions),
        "product_id": f"PROD-{random.randint(100, 999)}",
        "price": round(random.uniform(10.0, 500.0), 2)
    }

def save_to_s3(events: List[Dict[str, Any]]):
    """Zapisuje paczkę danych do S3 z użyciem partycjonowania po dacie."""
    now = datetime.now()
    partition_path = now.strftime("year=%Y/month=%m/day=%d")
    file_name = f"events_{now.strftime('%H%M%S_%f')}.json"
    s3_key = f"raw_data/{partition_path}/{file_name}"
    
    data_string = "\n".join([json.dumps(e) for e in events])
    
    try:
        s3_client.put_object(
            Bucket=BUCKET_NAME,
            Key=s3_key,
            Body=data_string
        )
        logging.info(f"Pomyślnie wysłano {len(events)} eventów do s3://{BUCKET_NAME}/{s3_key}")
    except Exception as e:
        logging.error(f"Błąd zapisu do S3: {e}")

def main():
    logging.info("Startowanie generatora (S3 Data Lake Mode)...")
    batch = []
    try:
        while True:
            batch.append(generate_event())
            
            if len(batch) >= 10:
                save_to_s3(batch)
                batch = []
                
            time.sleep(random.uniform(0.1, 0.5))
            
    except KeyboardInterrupt:
        logging.info("Zatrzymano generator.")

if __name__ == "__main__":
    main()