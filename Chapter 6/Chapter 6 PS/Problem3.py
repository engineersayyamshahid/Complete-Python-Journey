# A spam comment is defined as a text containing following keywords:
# "Make a lot of money", "buy now", "subscribe this", "click this". Write a program to detect these spams.


print("--------------- Spam Detector ----------------")

comment = input("Enter your comment: ")

spam_words = [
    "make a lot of money",
    "buy now",
    "subscribe this",
    "click this"
]

comment = comment.lower()

# this below line will check the words exit in the input then they gives message detected.
if any(word in comment for word in spam_words):
    print("Spam Detected!")
else:
    print("Not Spam.")
    
print(comment)