import sys

# To get the file_id from parameter passed from the task, we can use sys.argv to get the command line arguments. 
# The first argument (sys.argv[0]) is the script name, so we use sys.argv[1] to get the file_id.
file_id = sys.argv[1]

registry = spark.sql(f"""
    SELECT file_name, expected_extension
    FROM dev.control.file_registry
    WHERE file_id = '{file_id}'
    AND active_flag = 'Y'
""")

row = registry.first()

if row:

    file_name = row["file_name"]
    file_extension = row["expected_extension"]

    dbutils.jobs.taskValues.set("file_id", file_id)
    dbutils.jobs.taskValues.set("file_name", file_name)
    dbutils.jobs.taskValues.set("file_extension", file_extension)

    print("Files registered. Proceed to load...")
    print(f"File ID : {file_id}")
    print(f"File Name : {file_name}")
    print(f"File Extension : {file_extension}")

else:
    raise Exception(f"file_id {file_id} not registered.")