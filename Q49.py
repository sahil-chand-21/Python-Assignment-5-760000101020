# ASSIGNMENT 5 - QUESTION 49
# Program to rename a text file and then display its contents.
import os

initial_file_name = "temp.txt"
updated_file_name = "renamed_temp.txt"

if os.path.exists(updated_file_name):
    os.remove(updated_file_name)

with open(initial_file_name, "w", encoding="utf-8") as setup_file:
    setup_file.write("Content preserved after renaming the text file.")

os.rename(initial_file_name, updated_file_name)
print("Renamed '" + initial_file_name + "' to '" + updated_file_name + "'.")

with open(updated_file_name, "r", encoding="utf-8") as renamed_file:
    print("Contents of '" + updated_file_name + "':")
    print(renamed_file.read())
