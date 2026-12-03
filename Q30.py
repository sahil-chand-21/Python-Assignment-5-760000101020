# ASSIGNMENT 5 - QUESTION 30
# Program to demonstrate the use of close() and check whether a file is closed.

close_demo_file_name = "output.txt"

opened_file_handle = open(close_demo_file_name, "w", encoding="utf-8")
opened_file_handle.write("Testing close() and closed attribute.")

print("File Name: " + opened_file_handle.name)
print("Is file closed before calling close()? " + str(opened_file_handle.closed))

opened_file_handle.close()

print("Is file closed after calling close()?  " + str(opened_file_handle.closed))
