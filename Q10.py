# ASSIGNMENT 5 - QUESTION 10
# Program to display the contents of a file in reverse order of lines.

story_file_name = "sample.txt"

with open(story_file_name, "r", encoding="utf-8") as story_file:
    original_lines = story_file.readlines()

print("File contents in reverse order of lines:")
for reversed_line in reversed(original_lines):
    print(reversed_line.strip())
