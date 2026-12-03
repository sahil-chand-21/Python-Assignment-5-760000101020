# ASSIGNMENT 5 - QUESTION 25
# Program to demonstrate opening a file in write and read mode (w+).

write_read_file_name = "output.txt"

with open(write_read_file_name, "w+", encoding="utf-8") as write_read_file:
    write_read_file.write("Written using 'w+' mode and read back.")
    write_read_file.seek(0)
    read_back_content = write_read_file.read()
    print("Read back from 'w+' mode: " + read_back_content)
