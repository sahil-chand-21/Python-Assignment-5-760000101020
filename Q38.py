# ASSIGNMENT 5 - QUESTION 38
# Program to read a text file and convert all lowercase letters into uppercase letters in another file.

lowercase_source_file = "sample.txt"
uppercase_target_file = "output.txt"

with open(lowercase_source_file, "r", encoding="utf-8") as source_file:
    original_content = source_file.read()

converted_uppercase_content = original_content.upper()

with open(uppercase_target_file, "w", encoding="utf-8") as destination_file:
    destination_file.write(converted_uppercase_content)

print("Original Content:  " + original_content)
print("Uppercase Content: " + converted_uppercase_content)
print("Saved converted content to '" + uppercase_target_file + "'.")
