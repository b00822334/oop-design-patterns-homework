import json


class ConfigManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ConfigManager, cls).__new__(cls)
            cls._instance._config = {}
            cls._instance._load_config()
        return cls._instance

    def _load_config(self):
        with open("creational_patterns/singleton_pattern/config.json", "r") as file:
            self._config = json.load(file)

    @classmethod
    def get_instance(cls):
        return cls()

    def get(self, key: str):
        keys = key.split(".")
        value = self._config

        for k in keys:
            value = value[k]

        return value


def start_application():
    config = ConfigManager.get_instance()
    app_name = config.get("app.name")
    debug = config.get("app.debug")
    print(f"Starting {app_name} (debug={debug})")


def connect_database():
    config = ConfigManager.get_instance()
    db_host = config.get("database.host")
    db_port = config.get("database.port")
    print(f"Connecting to database at {db_host}:{db_port}")


def send_email(to: str, subject: str):
    config = ConfigManager.get_instance()
    smtp_host = config.get("email.smtp_host")
    sender = config.get("email.sender")
    print(f"Sending email to {to} with subject '{subject}' from {sender} via {smtp_host}")


def process_payment(amount: float):
    config = ConfigManager.get_instance()
    environment = config.get("payment.environment")
    api_key = config.get("payment.api_key")
    print(f"Processing {amount}€ in {environment} mode with API key {api_key}")


if __name__ == "__main__":
    start_application()
    connect_database()
    send_email("user@test.com", "Welcome")
    process_payment(99.99)