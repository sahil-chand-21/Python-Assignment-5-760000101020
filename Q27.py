# ASSIGNMENT 5 - QUESTION 27
# Program to display the current file pointer position using tell().

pointer_file_name = "sample.txt"

with open(pointer_file_name, "r", encoding="utf-8") as pointer_file:
    print("Initial Pointer Position: " + str(pointer_file.tell()))
    read_chunk = pointer_file.read(6)
    print("Read Text: '" + read_chunk + "'")
    print("Pointer Position after reading 6 chars: " + str(pointer_file.tell()))
