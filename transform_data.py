import pandas as pd
from pyspark.sql import SparkSession

INPUT_FILE = 'data/raw/ecommerce_transactions.csv'
OUTPUT_FILE = 'data/processed/category_revenue_summary.csv'

def transform_and_model_data_spark():
    #reading raw data ,performs aggregation using sparkSQL and saves the modeled data

    spark = SparkSession.builder\
        .appName("ecomemrceRevenueAnalysis")\
        .getOrCreate()
    
    print("Spark session intialized")

    try:
        #read the raw file
        print(f"Reading raw data from: {INPUT_FILE}")
        df_raw = spark.read.csv(INPUT_FILE, header=True, inferSchema=True)

        # Register the raw data into spark Dataframe
        df_raw.createOrReplaceTempView("transactions")
        print("Data loaded and registered as temporary view 'trans")

        #modeling: Aggregate total revenue by product Category
        print("modeling data: aggregating total revenue by categ")

        spark_sql_query = """
        Select 
          product_category,
          ROUND(SUM(total_price),2) as total_revenue,
          COUNT(transaction_id) AS transaction_count
        FROM transactions
        GROUP BY product_category
        ORDER BY total_revenue DESC
        """

        df_summary = spark.sql(spark_sql_query)

        #save the data ,coalesce(1) ensures the written as single CSV file
        #mode("Overwrite") ensures we dont get errors if the folder exists
        df_summary.coalesce(1).write.csv(
            path = OUTPUT_FILE,
            header= True,
            mode = "overwrite"
        )
        print(f"Successfully saved processed data to: {OUTPUT_FILE}")

    except Exception as e:
        print(f"An error occurred during transformation: {e}")

    finally:
        # Stop the Spark Session gracefully
        spark.stop()
        print("Spark Session stopped.")

# --- Execution ---
if __name__ == "__main__":
    transform_and_model_data_spark()