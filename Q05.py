# ASSIGNMENT 5 - QUESTION 05
# Program to read all lines of a file using the readlines() function.

records_file_name = "sample.txt"

with open(records_file_name, "r", encoding="utf-8") as records_file:
    all_lines_list = records_file.readlines()
    print("List returned by readlines(): " + str(all_lines_list))
    print("Displaying each line:")
    for single_line in all_lines_list:
        print(single_line.strip())
