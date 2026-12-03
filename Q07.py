# ASSIGNMENT 5 - QUESTION 07
# Program to count the total number of lines in a text file.

document_file_name = "sample.txt"

with open(document_file_name, "r", encoding="utf-8") as document_file:
    lines_collection = document_file.readlines()
    total_lines_count = len(lines_collection)

print("Total Number of Lines in " + document_file_name + ": " + str(total_lines_count))
