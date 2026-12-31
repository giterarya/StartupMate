
import json
from kafka import KafkaConsumer
from processing.validator import validate_event
from storage.database import insert_event

# Kafka configuration
KAFKA_SERVER = "localhost:9092"
KAFKA_TOPIC = "shopstream-events"


def start_consumer():

    print("SHOPSTREAM KAFKA CONSUMER STARTED")
    print("----------------------------------")

    consumer = KafkaConsumer(
        KAFKA_TOPIC,
        bootstrap_servers=[KAFKA_SERVER],
        auto_offset_reset="earliest",
        enable_auto_commit=False,
        group_id="shopstream-consumer-group",
        value_deserializer=lambda data: json.loads(data.decode("utf-8"))
    )

    print("Connected to Kafka successfully!")
    print("Connected to PostgreSQL through database module!")
    print("Data validation enabled!")
    print("Waiting for events...\n")

    try:
        for message in consumer:

            event = message.value

            print("\nNew event received:")
            print(json.dumps(event, indent=4))

            # Validate incoming event
            is_valid, message_status = validate_event(event)

            if not is_valid:
                print(f"INVALID EVENT: {message_status}")
                consumer.commit()
                print("Invalid event skipped.")
                print("----------------------------------")
                continue

            # Store valid event in PostgreSQL
            insert_event(event)

            # Commit offset after successful database insertion
            consumer.commit()

            print("Valid event stored successfully!")
            print("Kafka offset committed.")
            print("----------------------------------")

    except KeyboardInterrupt:
        print("\nConsumer stopped by user.")

    finally:
        consumer.close()
        print("Kafka connection closed.")


if __name__ == "__main__":
    start_consumer()
