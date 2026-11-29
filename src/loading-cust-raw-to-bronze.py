import sys

file_id = sys.argv[1]
file_name = sys.argv[2]
file_extension = sys.argv[3]

print(f"Job Start. Loading {file_name} to Bronze..")

# ============================================================
# Check if file_id is registered in table_registry table
# ============================================================

registry = spark.sql(f"""
    SELECT file_id, catalog_name, schema_name, table_name
    from dev.control.table_registry
    WHERE file_id = '{file_id}'
""")

row = registry.first()
if not row:
    raise Exception(
        f"No table mapping found for file_id {file_id} at table_registry. Please register the file_id in table_registry before proceeding or kindly check at table_registry if the file_id {file_id} is registered correctly."
    )    


print(f"file_id {file_id} is registered at table_registry. Proceed to load...")
# ============================================================
# Build Dynamic Paths
# ============================================================       
target_table = (
    f"{row['catalog_name']}."
    f"{row['schema_name']}."
    f"{row['table_name']}")    
source_file = f"/Volumes/dev/landingfiles/srcfiles/{file_name}.{file_extension}"

print(f"Source File : {source_file}")
print(f"Target Table: {target_table}")

# ============================================================
# Read Raw File
# ============================================================
df_raw = (
    spark.read
        .format(file_extension)
        .option("header", "true")
        .option("inferSchema", "true")
        .load(source_file)
)

# ============================================================
# Write Delta Bronze
# ============================================================
(
    df_raw.write
            .format("delta")
            .mode("append")
            .saveAsTable(target_table)
)



print(f"Successfully loaded to {target_table}")