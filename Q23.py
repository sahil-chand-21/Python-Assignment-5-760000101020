# ASSIGNMENT 5 - QUESTION 23
# Program to demonstrate opening a file in append mode (a).

append_demo_file_name = "output.txt"

with open(append_demo_file_name, "w", encoding="utf-8") as setup_file:
    setup_file.write("Original Line.\n")

with open(append_demo_file_name, "a", encoding="utf-8") as append_mode_file:
    print("Opened file in mode: " + append_mode_file.mode)
    append_mode_file.write("Appended Line using 'a' mode.\n")

with open(append_demo_file_name, "r", encoding="utf-8") as verify_file:
    print("File Contents:")
    print(verify_file.read())
