# ASSIGNMENT 5 - QUESTION 29
# Program to read a file from a specified file pointer position.

offset_file_name = "sample.txt"
starting_pointer_position = 10

with open(offset_file_name, "r", encoding="utf-8") as offset_file:
    offset_file.seek(starting_pointer_position)
    remaining_content = offset_file.read()
    print("Reading from byte position " + str(starting_pointer_position) + ":")
    print(remaining_content)
