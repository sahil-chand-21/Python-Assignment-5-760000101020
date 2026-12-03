# ASSIGNMENT 5 - QUESTION 34
# Program to count the occurrences of a particular word in a text file.

occurrence_file_name = "sample.txt"
target_word = "python"

with open(occurrence_file_name, "r", encoding="utf-8") as occurrence_file:
    full_text = occurrence_file.read()

cleaned_words = [word.strip(".,!?:;-%") for word in full_text.lower().split()]
word_occurrences = cleaned_words.count(target_word.lower())

print("Target Word: '" + target_word + "'")
print("Occurrences in File: " + str(word_occurrences))
