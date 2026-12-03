# ASSIGNMENT 5 - QUESTION 47
# Program to check whether a specified path represents a file or directory.
import os

sample_file_path = "sample.txt"
sample_directory_path = "."

for inspected_path in [sample_file_path, sample_directory_path]:
    if os.path.isfile(inspected_path):
        print("'" + inspected_path + "' represents a FILE.")
    elif os.path.isdir(inspected_path):
        print("'" + inspected_path + "' represents a DIRECTORY.")
    else:
        print("'" + inspected_path + "' does not exist.")
