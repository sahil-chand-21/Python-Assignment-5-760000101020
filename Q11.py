# ASSIGNMENT 5 - QUESTION 11
# Program to create a new text file and write a welcome message into it.

welcome_file_name = "output.txt"
welcome_message_text = "Welcome to Python Programming Assignment 5!\nHave a great learning journey."

with open(welcome_file_name, "w", encoding="utf-8") as output_file:
    output_file.write(welcome_message_text)

print("Successfully created '" + welcome_file_name + "' and wrote the welcome message.")
