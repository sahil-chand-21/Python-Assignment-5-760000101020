# ASSIGNMENT 5 - QUESTION 37
# Program to read a file and display only those lines that start with a particular character.

prefix_file_name = "sample.txt"
starting_character = "P"

print("Lines starting with '" + starting_character + "':")
with open(prefix_file_name, "r", encoding="utf-8") as prefix_file:
    for file_line in prefix_file:
        if file_line.startswith(starting_character):
            print(file_line.strip())
