# ASSIGNMENT 5 - QUESTION 02
# Program to read the entire contents of a file using the read() function.

target_file_name = "sample.txt"

with open(target_file_name, "r", encoding="utf-8") as text_file:
    entire_file_content = text_file.read()
    print("Entire File Contents using read():")
    print(entire_file_content)
