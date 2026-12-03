# ASSIGNMENT 5 - QUESTION 44
# Program to delete an existing file using the os module.
import os

disposable_file_name = "temp.txt"

with open(disposable_file_name, "w", encoding="utf-8") as setup_file:
    setup_file.write("This file will be deleted using os.remove().")

print("Created '" + disposable_file_name + "'. Exists: " + str(os.path.exists(disposable_file_name)))

if os.path.exists(disposable_file_name):
    os.remove(disposable_file_name)
    print("Deleted '" + disposable_file_name + "' using os.remove().")

print("Exists after deletion: " + str(os.path.exists(disposable_file_name)))
