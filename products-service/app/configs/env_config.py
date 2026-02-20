from dotenv import load_dotenv
import os

load_dotenv()


class EnvConfig:
    database_url = os.getenv("DATABASE_URL")
    kafka_bootstrap_servers = os.getenv("KAFKA_BOOTSTRAP_SERVERS")
    kafka_topic = os.getenv("KAFKA_TOPIC")

    app_host = os.getenv("APP_HOST")
    app_port = os.getenv("APP_PORT")


env_config = EnvConfig()
