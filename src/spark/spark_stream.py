from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json, col
from pyspark.sql.types import StructType, StructField, StringType
from utils.env import env
import os

os.environ["JAVA_HOME"] = "/opt/homebrew/opt/openjdk@17"  # adjust your path

spark = SparkSession.builder \
    .appName(env('SPARK_APP_NAME')) \
    .master(env('SPARK_MASTER')) \
    .config("spark.jars.packages", "org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.1") \
    .getOrCreate()


schema = StructType([
   StructField("op", StringType()),
   StructField("before", StringType()),
   StructField("after", StringType())
])


raw = spark.readStream.format("kafka") \
.option("kafka.bootstrap.servers", env('KAFKA_BROKER')) \
.option("subscribe", env('KAFKA_TOPIC')) \
.option("startingOffsets", env('KAFKA_OFFSET')) \
.load()


json_df = raw.select(from_json(col("value").cast("string"), schema).alias("data"))
cleaned = json_df.select("data.*")


query = cleaned.writeStream.outputMode("append").format("console").start()
query.awaitTermination()