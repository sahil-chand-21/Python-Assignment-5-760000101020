# ASSIGNMENT 5 - QUESTION 01
# Program to open an existing text file in read mode and display its contents.

sample_file_name = "sample.txt"

with open(sample_file_name, "r", encoding="utf-8") as reading_file:
    file_contents = reading_file.read()
    print("Contents of " + sample_file_name + ":")
    print(file_contents)
