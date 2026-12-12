
import os
import sys

# Configure Python executable for PySpark
os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, sum, count

# Create Spark Session
spark = SparkSession.builder \
    .appName("SparkClassDemo") \
    .master("local[*]") \
    .getOrCreate()

print("Spark Started Successfully!")
print("Spark Version:", spark.version)

# Create Dataset
data = [
    (1, "Rahul", "IT", 50000),
    (2, "Amit", "HR", 35000),
    (3, "Priya", "IT", 60000),
    (4, "Sneha", "Finance", 45000),
    (5, "Rohan", "HR", 40000),
    (6, "Neha", "Finance", 55000)
]

columns = ["ID", "Name", "Department", "Salary"]

# Create DataFrame
df = spark.createDataFrame(data, columns)

# Display DataFrame
df.show()

# Display Schema
df.printSchema()

# Select specific columns
df.select("Name", "Salary").show()

# Filter employees earning more than 45000
df.filter(df.Salary > 45000).show()

# Sort by salary
df.orderBy("Salary", ascending=False).show()

# Add a new column
df.withColumn("Bonus", df.Salary * 0.10).show()

# Remove duplicate records
df.distinct().show()

# Group by Department
df.groupBy("Department").agg(
    count("ID").alias("Total_Employees"),
    avg("Salary").alias("Average_Salary"),
    sum("Salary").alias("Total_Salary")
).show()

# Stop Spark Session
spark.stop()
