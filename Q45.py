# ASSIGNMENT 5 - QUESTION 45
# Program to create a new directory using the os module.
import os

new_directory_name = "sample_dir"

if not os.path.exists(new_directory_name):
    os.mkdir(new_directory_name)
    print("Directory '" + new_directory_name + "' created successfully using os.mkdir().")
else:
    print("Directory '" + new_directory_name + "' already exists.")

print("Is directory present? " + str(os.path.isdir(new_directory_name)))
