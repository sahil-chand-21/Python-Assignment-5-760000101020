# ASSIGNMENT 5 - QUESTION 18
# Program to write student details such as name, roll number and marks into a file.

student_record_file_name = "output.txt"
student_full_name = "Manish Paliwal"
student_roll_number = 2300905002
student_total_marks = 456

with open(student_record_file_name, "w", encoding="utf-8") as student_file:
    student_file.write("Student Name: " + student_full_name + "\n")
    student_file.write("Roll Number:  " + str(student_roll_number) + "\n")
    student_file.write("Total Marks:  " + str(student_total_marks) + "\n")

with open(student_record_file_name, "r", encoding="utf-8") as read_student_file:
    print("Stored Student Details:")
    print(read_student_file.read())
