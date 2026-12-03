# ASSIGNMENT 5 - QUESTION 09
# Program to display only those lines of a file that contain a particular word.

log_file_name = "sample.txt"
search_keyword = "Python"

print("Lines containing the word '" + search_keyword + "':")
with open(log_file_name, "r", encoding="utf-8") as log_file:
    for line_entry in log_file:
        if search_keyword in line_entry:
            print(line_entry.strip())
