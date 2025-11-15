import time
import random
import psycopg2
from utils.env import env


DSN = f"dbname={env('DB_NAME')} user={env('DB_USER')} password={env('DB_PASSWORD')} host={env('DB_HOST')} port={env('DB_PORT')}"


conn = psycopg2.connect(DSN)


try:
  while True:
    user_id = random.randint(1, 50)
    amount = round(random.uniform(10, 1000), 2)
    with conn.cursor() as cur:
      cur.execute("""
          CREATE TABLE IF NOT EXISTS orders (
              order_id SERIAL PRIMARY KEY,
              user_id INT NOT NULL,
              amount NUMERIC(10,2) NOT NULL,              
              created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
              updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
          )
         """)
      conn.commit()
      cur.execute("INSERT INTO orders(user_id,amount) VALUES (%s,%s,%s)",
             (user_id, amount))
      conn.commit()
      print(f"Inserted order for user {user_id}")
    time.sleep(random.uniform(0.5, 1.5))
except KeyboardInterrupt:
   conn.close()
