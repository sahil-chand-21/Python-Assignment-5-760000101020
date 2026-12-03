# ASSIGNMENT 5 - QUESTION 20
# Program to store the first 100 natural numbers in a text file.

natural_numbers_file_name = "output.txt"

with open(natural_numbers_file_name, "w", encoding="utf-8") as numbers_file:
    for natural_number in range(1, 101):
        numbers_file.write(str(natural_number) + "\n")

print("Successfully stored the first 100 natural numbers in '" + natural_numbers_file_name + "'.")
