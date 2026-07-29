# Regular Expressions (Regex)
import re

text = "My email is sayyam@gmail.com"

# Search
match = re.search(r"\S+@\S+", text)

if match:
    print("Email Found:", match.group())

# Find all numbers
text2 = "My marks are 90, 85 and 100"

numbers = re.findall(r"\d+", text2)
print(numbers)

# Replace
sentence = "I like Java"

new_sentence = re.sub("Java", "Python", sentence)
print(new_sentence)

# Split
text3 = "Apple,Banana,Mango"

fruits = re.split(",", text3)
print(fruits)