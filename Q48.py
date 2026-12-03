# ASSIGNMENT 5 - QUESTION 48
# Program to demonstrate the use of os.path.exists() and os.path.getsize().
import os

measured_file_name = "sample.txt"

if os.path.exists(measured_file_name):
    file_byte_size = os.path.getsize(measured_file_name)
    print("Path '" + measured_file_name + "' exists.")
    print("Size of '" + measured_file_name + "': " + str(file_byte_size) + " bytes")
else:
    print("Path '" + measured_file_name + "' does not exist.")
