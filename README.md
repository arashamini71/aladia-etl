# 1. Activate virtual environment
python3 -m venv .venv
source .venv/bin/activate
pip3 install -r requirements.txt
export PYTHONPATH=$(pwd)/src:$PYTHONPATH


# 2. Start services
docker-compose up -d



# 3. Register Debezium connector
python src/cdc/register_debezium_connector.py


# 4. Start PySpark ETL
python src/spark/spark_stream.py


# 5. Simulate DB writes
python src/db/simulate_writes.py