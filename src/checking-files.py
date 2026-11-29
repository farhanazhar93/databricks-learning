import sys

file_id = sys.argv[1]

print("Job Start. Checking files..")
print("Files available, checking at file_registry table...")

registry = spark.sql(f"""
SELECT file_name
FROM dev.control.file_registry
WHERE file_id = '{file_id}'
  AND active_flag = 'Y'
""")

if registry.count() > 0:

    file_name = registry.first()["file_name"]

    print("Files registered. Proceed to load...")
    print(f"File Name : {file_name}")

else:

    print("Files not registered.")
    raise Exception(f"file_id {file_id} not registered.")