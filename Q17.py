# ASSIGNMENT 5 - QUESTION 17
# Program to copy the contents of one text file into another file.

original_file_name = "sample.txt"
copied_file_name = "output.txt"

with open(original_file_name, "r", encoding="utf-8") as source_file:
    copied_data = source_file.read()

with open(copied_file_name, "w", encoding="utf-8") as destination_file:
    destination_file.write(copied_data)

print("Copied contents from '" + original_file_name + "' to '" + copied_file_name + "':")
print(copied_data)
