from pyspark.sql.functions import (
    current_timestamp,
    current_date,
    lit
)

# ============================================================
# Parameters
# ============================================================
dbutils.widgets.text("file_id", "")
file_id = dbutils.widgets.get("file_id")

print("Starting Raw -> Bronze process...")

# ============================================================
# Get File Metadata
# ============================================================
file_config = spark.sql(f"""
SELECT
    file_name
FROM dev.control.file_registry
WHERE file_id = {file_id}
  AND active_flg = 'Y'
""").first()

if not file_config:
    raise Exception(
        f"Active configuration not found for file_id = {file_id}"
    )

file_name = file_config["file_name"]

# ============================================================
# Build Dynamic Paths
# ============================================================
source_file = f"/Volumes/dev/landingfiles/srcfiles/{file_name}.csv"
target_table = f"dev.bronze.{file_name}"

print(f"Source File : {source_file}")
print(f"Target Table: {target_table}")

# ============================================================
# Read Raw File
# ============================================================
df_raw = (
    spark.read
         .format("csv")
         .option("header", "true")
         .option("inferSchema", "true")
         .load(source_file)
)

# ============================================================
# Write Delta Bronze
# ============================================================
(
    df_bronze.write
             .format("delta")
             .mode("append")
             .saveAsTable(target_table)
)

print(f"Successfully loaded to {target_table}")