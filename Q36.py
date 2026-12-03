# ASSIGNMENT 5 - QUESTION 36
# Program to find the longest word in a text file.

longest_word_file_name = "sample.txt"

with open(longest_word_file_name, "r", encoding="utf-8") as word_file:
    words_in_file = [word.strip(".,!?:;-%") for word in word_file.read().split()]

longest_word_found = ""
for candidate_word in words_in_file:
    if len(candidate_word) > len(longest_word_found):
        longest_word_found = candidate_word

print("Longest Word in File: " + longest_word_found)
print("Length of Longest Word: " + str(len(longest_word_found)))
