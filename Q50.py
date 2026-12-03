# ASSIGNMENT 5 - QUESTION 50
# Program to create a text file, write data into it, read its contents, close it and finally delete it.
import os

lifecycle_file_name = "temp.txt"

# 1. Create and write data
created_file = open(lifecycle_file_name, "w", encoding="utf-8")
created_file.write("Complete File Lifecycle Demonstration in Python.")
created_file.close()
print("1. Created and wrote data to '" + lifecycle_file_name + "'.")

# 2. Read contents and close
readable_file = open(lifecycle_file_name, "r", encoding="utf-8")
file_data = readable_file.read()
print("2. Read Contents: " + file_data)
readable_file.close()
print("3. Closed File? " + str(readable_file.closed))

# 3. Delete the file
if os.path.exists(lifecycle_file_name):
    os.remove(lifecycle_file_name)
    print("4. Deleted '" + lifecycle_file_name + "'. Exists now? " + str(os.path.exists(lifecycle_file_name)))
