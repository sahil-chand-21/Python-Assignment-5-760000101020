# ASSIGNMENT 5 - QUESTION 41
# Program to check whether a specified file exists using standard file-related functions.
import os

checked_file_name = "sample.txt"

if os.path.isfile(checked_file_name):
    print("The file '" + checked_file_name + "' exists.")
else:
    print("The file '" + checked_file_name + "' does not exist.")

missing_file_name = "non_existent_file.txt"
try:
    with open(missing_file_name, "r", encoding="utf-8") as missing_file:
        print(missing_file.read())
except FileNotFoundError:
    print("Verified with open(): '" + missing_file_name + "' does not exist.")
