from pyspark.sql.window import Window
from pyspark.sql.functions import col,row_number, rank, dense_rank, sum, avg, lag, lead, count

dept_window = Window.partitionBy('department').oderBy(col('salary'), desc())

running_window = Window.partitionBy