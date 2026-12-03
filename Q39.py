# ASSIGNMENT 5 - QUESTION 39
# Program to read a file and write its contents into another file in reverse character order.

forward_source_file = "sample.txt"
reverse_target_file = "output.txt"

with open(forward_source_file, "r", encoding="utf-8") as source_file:
    forward_content = source_file.read()

reversed_character_content = forward_content[::-1]

with open(reverse_target_file, "w", encoding="utf-8") as reverse_file:
    reverse_file.write(reversed_character_content)

print("Original Content: " + forward_content)
print("Reversed Content: " + reversed_character_content)
