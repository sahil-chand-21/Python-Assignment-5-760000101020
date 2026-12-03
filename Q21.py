# ASSIGNMENT 5 - QUESTION 21
# Program to demonstrate opening a file in read mode (r).

read_demo_file_name = "sample.txt"

with open(read_demo_file_name, "r", encoding="utf-8") as read_mode_file:
    print("File Mode: " + read_mode_file.mode)
    print("Content:   " + read_mode_file.read().strip())
