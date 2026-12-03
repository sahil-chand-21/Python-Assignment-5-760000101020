# ASSIGNMENT 5 - QUESTION 03
# Program to read only the first 10 characters from a file.

source_file_name = "sample.txt"

with open(source_file_name, "r", encoding="utf-8") as character_file:
    first_ten_characters = character_file.read(10)
    print("First 10 characters from the file:")
    print(first_ten_characters)
