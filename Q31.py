# ASSIGNMENT 5 - QUESTION 31
# Program to count the number of vowels in a text file.

vowel_file_name = "sample.txt"
vowel_characters = ['a', 'e', 'i', 'o', 'u']

with open(vowel_file_name, "r", encoding="utf-8") as vowel_file:
    file_text = vowel_file.read()

vowels_count = 0
for single_char in file_text.lower():
    if single_char in vowel_characters:
        vowels_count += 1

print("File Text: " + file_text)
print("Total Vowels in File: " + str(vowels_count))
