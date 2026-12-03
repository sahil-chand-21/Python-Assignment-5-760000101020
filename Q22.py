# ASSIGNMENT 5 - QUESTION 22
# Program to demonstrate opening a file in write mode (w).

write_demo_file_name = "output.txt"

with open(write_demo_file_name, "w", encoding="utf-8") as write_mode_file:
    print("Opened file in mode: " + write_mode_file.mode)
    write_mode_file.write("Data written using write mode ('w').\n")

print("Successfully wrote data to '" + write_demo_file_name + "'.")
