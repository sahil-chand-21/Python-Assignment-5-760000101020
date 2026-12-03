# ASSIGNMENT 5 - QUESTION 42
# Program to display the name and other available information of a file using appropriate file-related functions.
import os

info_file_name = "sample.txt"

with open(info_file_name, "r", encoding="utf-8") as inspected_file:
    print("File Name:     " + inspected_file.name)
    print("Opening Mode:  " + inspected_file.mode)
    print("Encoding:      " + str(inspected_file.encoding))
    print("Is Closed:     " + str(inspected_file.closed))

print("File Size:     " + str(os.path.getsize(info_file_name)) + " bytes")
print("Absolute Path: " + os.path.abspath(info_file_name))
