
import json
import random
import time
import uuid
from kafka import KafkaProducer
from datetime import datetime, timezone
from pathlib import Path


# -------------------------------
# SHOPSTREAM EVENT GENERATOR
# -------------------------------

EVENT_COUNT = 30
DELAY = 0.5
# Kafka Configuration
KAFKA_SERVER = "localhost:9092"
KAFKA_TOPIC = "shopstream-events"

PRODUCTS = [
    "product_101",
    "product_102",
    "product_103",
    "product_104",
    "product_105"
]

CITIES = [
    "Indore",
    "Mumbai",
    "Delhi",
    "Bangalore",
    "Pune"
]

EVENT_TYPES = [
    "view_product",
    "add_to_cart",
    "purchase"
]


# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Output file
OUTPUT_FILE = BASE_DIR / "data" / "raw" / "events.jsonl"

def create_kafka_producer():

    producer = KafkaProducer(

        bootstrap_servers=[KAFKA_SERVER],

        value_serializer=lambda event: json.dumps(event).encode("utf-8"),

        acks="all",

        retries=5

    )

    return producer

def generate_event():

    event_type = random.choice(EVENT_TYPES)

    product_id = random.choice(PRODUCTS)

    user_id = f"user_{random.randint(100, 999)}"

    quantity = 0

    if event_type in ["add_to_cart", "purchase"]:
        quantity = random.randint(1, 3)

    unit_price = random.choice([499, 999, 1499, 1999])

    total_amount = 0

    if event_type == "purchase":
        total_amount = quantity * unit_price

    event = {

        "event_id": str(uuid.uuid4()),

        "event_type": event_type,

        "event_time": datetime.now(
            timezone.utc
        ).isoformat(),

        "user_id": user_id,

        "product_id": product_id,

        "quantity": quantity,

        "unit_price": unit_price,

        "total_amount": total_amount,

        "city": random.choice(CITIES)

    }

    return event


def start_generator():

    print("SHOPSTREAM EVENT GENERATOR STARTED")

    print("----------------------------------")

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )
    producer = create_kafka_producer()

    print("Connected to Kafka successfully!")
    

    with open(OUTPUT_FILE, "a", encoding="utf-8") as file:

        for i in range(EVENT_COUNT):

            event = generate_event()


            json_line = json.dumps(event)

            # Save event locally
            file.write(json_line + "\n")
            file.flush()

            # Send event to Kafka
            future = producer.send(
                KAFKA_TOPIC,
                value=event
            )

            # Wait for Kafka acknowledgement
            future.get(timeout=10)

            print(f"Event {i + 1} sent to Kafka")
            print(f"Event {i + 1}: {event}")
            

            time.sleep(DELAY)

    print("----------------------------------")

    print("EVENT GENERATION COMPLETED")

    print(f"Saved at: {OUTPUT_FILE}")

    # Close Kafka connection
    producer.flush()
    producer.close()

    print("Kafka connection closed successfully!")


if __name__ == "__main__":

    start_generator()
