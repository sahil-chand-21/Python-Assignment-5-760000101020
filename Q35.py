# ASSIGNMENT 5 - QUESTION 35
# Program to search for a specific word in a file and display whether it exists.

search_file_name = "sample.txt"
searched_word = "Dehradun"

with open(search_file_name, "r", encoding="utf-8") as search_file:
    file_words = [word.strip(".,!?:;-%") for word in search_file.read().split()]

if searched_word in file_words:
    print("The word '" + searched_word + "' EXISTS in the file.")
else:
    print("The word '" + searched_word + "' does NOT exist in the file.")
