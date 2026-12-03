# ASSIGNMENT 5 - QUESTION 13
# Program to write multiple lines into a file using the writelines() function.

subjects_file_name = "output.txt"
lines_to_write = [
    "Subject 1:  Object Oriented Programming \n",
    "Subject 2: Python Programming\n",
    "Subject 3: Digital Electronic\n",
    "Subject 4: Data Structures and Algorithm\n"
]

with open(subjects_file_name, "w", encoding="utf-8") as subjects_file:
    subjects_file.writelines(lines_to_write)

print("Multiple lines written to '" + subjects_file_name + "' using writelines().")
