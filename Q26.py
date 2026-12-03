# ASSIGNMENT 5 - QUESTION 26
# Program to demonstrate opening a file in append and read mode (a+).

append_read_file_name = "output.txt"

with open(append_read_file_name, "w", encoding="utf-8") as setup_file:
    setup_file.write("First line.\n")

with open(append_read_file_name, "a+", encoding="utf-8") as append_read_file:
    append_read_file.write("Appended line in 'a+' mode.\n")
    append_read_file.seek(0)
    full_file_content = append_read_file.read()
    print("Full content read using 'a+' mode:")
    print(full_file_content)
