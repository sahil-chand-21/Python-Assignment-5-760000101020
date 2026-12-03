# ASSIGNMENT 5 - QUESTION 19
# Program to store the multiplication table of a given number in a text file.

table_file_name = "output.txt"
given_table_number = 9

with open(table_file_name, "w", encoding="utf-8") as table_file:
    table_file.write("Multiplication Table of " + str(given_table_number) + ":\n")
    for multiplier_value in range(1, 11):
        product_result = given_table_number * multiplier_value
        table_file.write(str(given_table_number) + " x " + str(multiplier_value) + " = " + str(product_result) + "\n")

with open(table_file_name, "r", encoding="utf-8") as read_table_file:
    print(read_table_file.read())
