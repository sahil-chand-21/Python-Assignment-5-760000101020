# ASSIGNMENT 5 - QUESTION 14
# Program to accept text from the user and store it in a file.

user_output_file_name = "output.txt"
entered_user_text = input("Enter text to store in file (default 'Python Assignment 5 User Input'): ").strip()
if not entered_user_text:
    entered_user_text = "Python Assignment 5 User Input"

with open(user_output_file_name, "w", encoding="utf-8") as user_file:
    user_file.write(entered_user_text + "\n")

print("Stored text in '" + user_output_file_name + "': " + entered_user_text)
