# ASSIGNMENT 5 - QUESTION 06
# Program to count the total number of characters in a text file.

article_file_name = "sample.txt"

with open(article_file_name, "r", encoding="utf-8") as article_file:
    article_content = article_file.read()
    total_character_count = len(article_content)

print("File Content: " + article_content)
print("Total Number of Characters: " + str(total_character_count))
