import time
from abc import ABC, abstractmethod


class DataPipeline(ABC):
    def __init__(self, source: str):
        self.source = source
        self.data = None

    def run(self) -> str:
        self.connect()
        self.extract()
        self.transform()
        self.validate()
        self.load()
        self.cleanup()
        return f"{self.get_pipeline_name()} Pipeline finished"

    @abstractmethod
    def connect(self) -> None:
        pass

    @abstractmethod
    def extract(self) -> None:
        pass

    @abstractmethod
    def transform(self) -> None:
        pass

    @abstractmethod
    def validate(self) -> None:
        pass

    def load(self) -> None:
        print("Loading data to destination...")
        time.sleep(0.5)
        print(f"Loaded {len(self.data)} records successfully")

    def cleanup(self) -> None:
        print("Cleaning up resources...")
        self.data = None
        print("Cleanup complete")

    @abstractmethod
    def get_pipeline_name(self) -> str:
        pass


class CSVPipeline(DataPipeline):
    def connect(self) -> None:
        print(f"Connecting to CSV file: {self.source}")
        time.sleep(0.5)
        print("CSV connection established")

    def extract(self) -> None:
        print("Extracting data from CSV...")
        self.data = [
            {"id": 1, "name": "Alice", "age": 30},
            {"id": 2, "name": "Bob", "age": 25}
        ]
        print(f"Extracted {len(self.data)} records")

    def transform(self) -> None:
        print("Transforming CSV data...")
        for record in self.data:
            record["age"] = int(record["age"])
            record["name"] = record["name"].upper()
        print("Transformation complete")

    def validate(self) -> None:
        print("Validating data...")
        for record in self.data:
            if "id" not in record or "name" not in record:
                raise ValueError("Invalid record structure")
        print("Validation passed")

    def get_pipeline_name(self) -> str:
        return "CSV"


class APIPipeline(DataPipeline):
    def connect(self) -> None:
        print(f"Connecting to API: {self.source}")
        time.sleep(0.5)
        print("API connection established")

    def extract(self) -> None:
        print("Extracting data from API...")
        self.data = [
            {"user_id": 101, "username": "charlie", "score": 85},
            {"user_id": 102, "username": "diana", "score": 92}
        ]
        print(f"Extracted {len(self.data)} records")

    def transform(self) -> None:
        print("Transforming API data...")
        for record in self.data:
            record["score"] = int(record["score"])
            record["username"] = record["username"].lower()
            record["grade"] = "A" if record["score"] >= 90 else "B"
        print("Transformation complete")

    def validate(self) -> None:
        print("Validating data...")
        for record in self.data:
            if "user_id" not in record or "username" not in record:
                raise ValueError("Invalid record structure")
        print("Validation passed")

    def get_pipeline_name(self) -> str:
        return "API"


class DatabasePipeline(DataPipeline):
    def connect(self) -> None:
        print(f"Connecting to database: {self.source}")
        time.sleep(0.5)
        print("Database connection established")

    def extract(self) -> None:
        print("Extracting data from database...")
        self.data = [
            {"product_id": 501, "product_name": "Laptop", "price": 1200},
            {"product_id": 502, "product_name": "Mouse", "price": 25}
        ]
        print(f"Extracted {len(self.data)} records")

    def transform(self) -> None:
        print("Transforming database data...")
        for record in self.data:
            record["price"] = float(record["price"])
            record["product_name"] = record["product_name"].title()
            record["tax"] = record["price"] * 0.2
        print("Transformation complete")

    def validate(self) -> None:
        print("Validating data...")
        for record in self.data:
            if "product_id" not in record or "price" not in record:
                raise ValueError("Invalid record structure")
        print("Validation passed")

    def get_pipeline_name(self) -> str:
        return "Database"


class XMLPipeline(DataPipeline):
    def connect(self) -> None:
        print(f"Connecting to XML file: {self.source}")
        time.sleep(0.5)
        print("XML connection established")

    def extract(self) -> None:
        print("Extracting data from XML...")
        self.data = [
            {"order_id": 9001, "customer": "emma", "total": 320},
            {"order_id": 9002, "customer": "liam", "total": 150}
        ]
        print(f"Extracted {len(self.data)} records")

    def transform(self) -> None:
        print("Transforming XML data...")
        for record in self.data:
            record["total"] = float(record["total"])
            record["customer"] = record["customer"].title()
            record["status"] = "Processed"
        print("Transformation complete")

    def validate(self) -> None:
        print("Validating data...")
        for record in self.data:
            if "order_id" not in record or "total" not in record:
                raise ValueError("Invalid record structure")
        print("Validation passed")

    def get_pipeline_name(self) -> str:
        return "XML"


if __name__ == "__main__":
    print("RUNNING CSV PIPELINE")
    print("=" * 70)
    csv_pipeline = CSVPipeline("data/users.csv")
    result = csv_pipeline.run()
    print(f"\n{result}\n")

    print("RUNNING API PIPELINE")
    print("=" * 70)
    api_pipeline = APIPipeline("https://api.example.com/users")
    result = api_pipeline.run()
    print(f"\n{result}\n")

    print("RUNNING DATABASE PIPELINE")
    print("=" * 70)
    db_pipeline = DatabasePipeline("postgresql://localhost/mydb")
    result = db_pipeline.run()
    print(f"\n{result}\n")

    print("RUNNING XML PIPELINE (NEW!)")
    print("=" * 70)
    xml_pipeline = XMLPipeline("data/orders.xml")
    result = xml_pipeline.run()
    print(f"\n{result}\n")