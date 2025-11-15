import requests
from utils.env import env


connector = {
  "name": env("DEBEZIUM_CONNECTOR_NAME"),
  "config": {
    "connector.class": "io.debezium.connector.postgresql.PostgresConnector",
    "plugin.name": "pgoutput",
    "database.hostname": env("DB_HOST"),
    "database.port": env("DB_PORT"),
    "database.user": env("DB_USER"),
    "database.password": env("DB_PASSWORD"),
    "database.dbname": env("DB_NAME"),
    "topic.prefix": "postgres",
    "table.include.list": "public.orders",
    "publication.autocreate.mode": "filtered"
  }
}


r = requests.post(f"{env('DEBEZIUM_CONNECT_URL')}/connectors", json=connector)
print(r.status_code, r.text)