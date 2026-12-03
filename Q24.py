# ASSIGNMENT 5 - QUESTION 24
# Program to demonstrate opening a file in read and write mode (r+).

read_write_file_name = "output.txt"

with open(read_write_file_name, "w", encoding="utf-8") as setup_file:
    setup_file.write("Hello World! Python Programming.")

with open(read_write_file_name, "r+", encoding="utf-8") as read_write_file:
    initial_content = read_write_file.read()
    print("Initial Content read in 'r+' mode: " + initial_content)
    read_write_file.seek(0)
    read_write_file.write("Hi   ")

with open(read_write_file_name, "r", encoding="utf-8") as verify_file:
    print("Updated Content after writing in 'r+' mode: " + verify_file.read())
