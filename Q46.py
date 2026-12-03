# ASSIGNMENT 5 - QUESTION 46
# Program to display all filenames present in a specified directory.
import os

target_directory_path = "."

entries_in_directory = os.listdir(target_directory_path)

print("Files present in directory '" + os.path.abspath(target_directory_path) + "':")
for entry_name in entries_in_directory:
    if os.path.isfile(os.path.join(target_directory_path, entry_name)):
        print("- " + entry_name)
