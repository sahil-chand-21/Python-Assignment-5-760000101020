# ASSIGNMENT 5 - QUESTION 40
# Program to merge the contents of two text files into a third file.

first_input_file = "sample.txt"
second_input_file = "temp.txt"
merged_output_file = "output.txt"

with open(second_input_file, "w", encoding="utf-8") as setup_two:
    setup_two.write("Merged Line: Additional contents from second file.\n")

with open(first_input_file, "r", encoding="utf-8") as file_one:
    first_file_data = file_one.read()

with open(second_input_file, "r", encoding="utf-8") as file_two:
    second_file_data = file_two.read()

with open(merged_output_file, "w", encoding="utf-8") as merged_file:
    merged_file.write(first_file_data + second_file_data)

with open(merged_output_file, "r", encoding="utf-8") as verify_merged:
    print("Merged File Contents:")
    print(verify_merged.read())
