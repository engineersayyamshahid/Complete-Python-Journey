# 1. Write a program to create a dictionary of Hindi words with values as their English translation. Provide user with an option to look it up!

words = {
    "madad" : "Help",
    "chai" : "Tea",
    "panka" : "Fan"
}

word = input("Enter Word to check its English Meaning like (madad,chai,panka): ");
print(words[word]);