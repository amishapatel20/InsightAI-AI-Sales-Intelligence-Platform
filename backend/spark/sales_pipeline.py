"""Build bronze, silver, and gold sales datasets with Apache Spark."""

import argparse
from pathlib import Path

from pyspark.sql import DataFrame, SparkSession, functions as F


def create_spark_session(app_name: str = "InsightAI Sales Pipeline") -> SparkSession:
    """Create a Spark session suitable for local execution or cluster submission."""
    return SparkSession.builder.appName(app_name).getOrCreate()


def clean_sales_data(raw_sales: DataFrame) -> DataFrame:
    """Standardize types, remove duplicate records, and derive date dimensions."""
    return (
        raw_sales
        .withColumn("Order Date", F.to_date("Order Date", "dd/MM/yyyy"))
        .withColumn("Ship Date", F.to_date("Ship Date", "dd/MM/yyyy"))
        .withColumn("Postal Code", F.coalesce(F.col("Postal Code"), F.lit(0)))
        .withColumn("Sales", F.col("Sales").cast("double"))
        .dropDuplicates()
        .withColumn("Year", F.year("Order Date"))
        .withColumn("Month", F.month("Order Date"))
        .withColumn("Month Name", F.date_format("Order Date", "MMMM"))
        .withColumn("Quarter", F.quarter("Order Date"))
    )


def write_gold_aggregates(clean_sales: DataFrame, output_path: str) -> None:
    """Materialize reusable business aggregates for dashboards and model features."""
    aggregates = {
        "monthly_sales": clean_sales.groupBy("Year", "Month", "Month Name").agg(
            F.sum("Sales").alias("sales"),
            F.countDistinct("Order ID").alias("orders"),
        ),
        "region_sales": clean_sales.groupBy("Region").agg(
            F.sum("Sales").alias("sales"),
            F.countDistinct("Order ID").alias("orders"),
            F.countDistinct("Customer ID").alias("customers"),
        ),
        "product_sales": clean_sales.groupBy(
            "Product ID", "Product Name", "Category", "Sub-Category"
        ).agg(
            F.sum("Sales").alias("sales"),
            F.countDistinct("Order ID").alias("orders"),
        ),
    }
    for name, aggregate in aggregates.items():
        aggregate.write.mode("overwrite").parquet(
            str(Path(output_path) / "gold" / name)
        )


def run_pipeline(input_path: str, output_path: str) -> None:
    """Run the medallion pipeline from a CSV source into partitioned Parquet."""
    spark = create_spark_session()
    try:
        raw_sales = spark.read.option("header", True).csv(input_path)
        raw_sales.write.mode("overwrite").parquet(
            str(Path(output_path) / "bronze" / "sales")
        )

        clean_sales = clean_sales_data(raw_sales)
        clean_sales.write.mode("overwrite").partitionBy("Year").parquet(
            str(Path(output_path) / "silver" / "sales")
        )
        write_gold_aggregates(clean_sales, output_path)
    finally:
        spark.stop()


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create InsightAI bronze, silver, and gold sales datasets."
    )
    parser.add_argument("--input", required=True, help="Path to the source sales CSV.")
    parser.add_argument(
        "--output",
        required=True,
        help="Directory where bronze, silver, and gold Parquet data is written.",
    )
    return parser.parse_args()


if __name__ == "__main__":
    arguments = parse_arguments()
    run_pipeline(arguments.input, arguments.output)
