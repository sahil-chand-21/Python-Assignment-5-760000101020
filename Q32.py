# ASSIGNMENT 5 - QUESTION 32
# Program to count the number of uppercase and lowercase letters in a file.

case_file_name = "sample.txt"

with open(case_file_name, "r", encoding="utf-8") as case_file:
    file_content = case_file.read()

uppercase_count = 0
lowercase_count = 0

for character_item in file_content:
    if character_item.isupper():
        uppercase_count += 1
    elif character_item.islower():
        lowercase_count += 1

print("File Content: " + file_content)
print("Uppercase Letters Count: " + str(uppercase_count))
print("Lowercase Letters Count: " + str(lowercase_count))
