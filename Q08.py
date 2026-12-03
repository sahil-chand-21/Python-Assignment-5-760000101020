# ASSIGNMENT 5 - QUESTION 08
# Program to count the total number of words in a text file.

essay_file_name = "sample.txt"

with open(essay_file_name, "r", encoding="utf-8") as essay_file:
    essay_text = essay_file.read()
    words_list = essay_text.split()
    total_words_count = len(words_list)

print("File Text: " + essay_text)
print("Total Number of Words: " + str(total_words_count))
