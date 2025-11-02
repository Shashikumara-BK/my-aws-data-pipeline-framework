from pyspark.sql import SparkSession

def transform_pyspark(input_path, output_path):
    spark = SparkSession.builder.appName('transform').getOrCreate()
    df = spark.read.csv(input_path, header=True, inferSchema=True)
    df = df.na.drop()
    df = df.withColumn('ingested_at', df['_c0'])  # placeholder transform
    df.write.csv(output_path, header=True, mode='overwrite')
    spark.stop()
