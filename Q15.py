# ASSIGNMENT 5 - QUESTION 15
# Program to append additional text to an existing file.

journal_file_name = "output.txt"

additional_entry = "Appended Entry: Practiced append mode in Python.\n"

with open(journal_file_name, "a", encoding="utf-8") as journal_file:
    journal_file.write(additional_entry)

with open(journal_file_name, "r", encoding="utf-8") as verify_file:
    print("Updated contents of '" + journal_file_name + "':")
    print(verify_file.read())
