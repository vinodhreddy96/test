
from pyspark.sql import SparkSession
import time

spark = SparkSession.builder \
    .appName("MyFirstSparkJob") \
    .master("local[*]") \
    .getOrCreate()

print("Spark Version:", spark.version)

data = [(1, "Vinodh"), (2, "Ravi"), (3, "Kiran")]

df = spark.createDataFrame(data, ["id", "name"])

df.show()

time.sleep(3600)
spark.stop()
