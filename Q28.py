# ASSIGNMENT 5 - QUESTION 28
# Program to change the file pointer position using seek().

seek_file_name = "sample.txt"

with open(seek_file_name, "r", encoding="utf-8") as seek_file:
    print("Initial Position: " + str(seek_file.tell()))
    seek_file.seek(10)
    print("Position after seek(10): " + str(seek_file.tell()))
    print("Next 5 characters: " + seek_file.read(5))
    seek_file.seek(0)
    print("Position reset with seek(0): " + str(seek_file.tell()))
