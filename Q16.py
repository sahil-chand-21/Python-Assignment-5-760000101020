# ASSIGNMENT 5 - QUESTION 16
# Program to demonstrate the difference between write mode and append mode.

mode_demo_file_name = "output.txt"

# Write mode ('w') creates a new file or overwrites existing content
with open(mode_demo_file_name, "w", encoding="utf-8") as write_file:
    write_file.write("First write using 'w' mode.\n")

with open(mode_demo_file_name, "w", encoding="utf-8") as overwrite_file:
    overwrite_file.write("Second write using 'w' mode (overwrote previous line).\n")

with open(mode_demo_file_name, "r", encoding="utf-8") as check_after_write:
    print("After 'w' mode:")
    print(check_after_write.read().strip())

# Append mode ('a') preserves existing content and adds at the end
with open(mode_demo_file_name, "a", encoding="utf-8") as append_file:
    append_file.write("Third write using 'a' mode (appended without overwriting).\n")

with open(mode_demo_file_name, "r", encoding="utf-8") as check_after_append:
    print("\nAfter 'a' mode:")
    print(check_after_append.read().strip())
