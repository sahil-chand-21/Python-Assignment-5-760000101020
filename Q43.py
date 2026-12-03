# ASSIGNMENT 5 - QUESTION 43
# Program to rename an existing file using the os module.
import os

old_file_name = "temp.txt"
new_file_name = "renamed_temp.txt"

# Remove target name if it exists from an earlier run
if os.path.exists(new_file_name):
    os.remove(new_file_name)

with open(old_file_name, "w", encoding="utf-8") as setup_file:
    setup_file.write("This file will be renamed using os.rename().")

os.rename(old_file_name, new_file_name)

print("Successfully renamed '" + old_file_name + "' to '" + new_file_name + "'.")
print("Does new file exist? " + str(os.path.exists(new_file_name)))
