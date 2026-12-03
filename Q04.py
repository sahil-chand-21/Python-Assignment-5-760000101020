# ASSIGNMENT 5 - QUESTION 04
# Program to read a file line by line using the readline() function.

notes_file_name = "sample.txt"

with open(notes_file_name, "r", encoding="utf-8") as notes_file:
    print("Reading file line by line using readline():")
    current_line = notes_file.readline()
    line_number = 1
    while current_line:
        print("Line " + str(line_number) + ": " + current_line.strip())
        current_line = notes_file.readline()
        line_number += 1
