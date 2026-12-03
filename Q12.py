# ASSIGNMENT 5 - QUESTION 12
# Program to write five student names into a text file.

students_file_name = "output.txt"
student_names_list = ["Sahil Chand", "Bhavesh Bisht", "Manish Paliwal", "Sneha Bisht", "Mayank Rawat"]

with open(students_file_name, "w", encoding="utf-8") as students_file:
    for student_name in student_names_list:
        students_file.write(student_name + "\n")

print("Five student names written to '" + students_file_name + "':")
for student_name in student_names_list:
    print("- " + student_name)
