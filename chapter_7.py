# Joins

from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.appName("Chapter 7").getOrCreate()

# Read the data
df = spark.read.csv("data/mtcars.csv", header=True, inferSchema=True)
df.show()

employee = spark.DataFrame(
    [(1, 'adi'), (2,'shu')], ['id','name']
)

department = spark.DataFrame(
    [(5,1),(2,6)],['id', 'emp_id']
)

employee.join(department, employee.col('id')==department.col('emp_id'), 'inner').select(employee.col('name'), department.col('id').alias('emp_dept_id')).show()

# broadcast
result = large_df.join(broadcast(small_df), 'join_key')