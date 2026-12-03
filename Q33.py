# ASSIGNMENT 5 - QUESTION 33
# Program to count the number of digits and special characters in a text file.

mixed_file_name = "sample.txt"

with open(mixed_file_name, "r", encoding="utf-8") as mixed_file:
    mixed_text = mixed_file.read()

digits_count = 0
special_chars_count = 0

for character_symbol in mixed_text:
    if character_symbol.isdigit():
        digits_count += 1
    elif not character_symbol.isalpha() and not character_symbol.isspace():
        special_chars_count += 1

print("File Content: " + mixed_text)
print("Digits Count:             " + str(digits_count))
print("Special Characters Count: " + str(special_chars_count))
