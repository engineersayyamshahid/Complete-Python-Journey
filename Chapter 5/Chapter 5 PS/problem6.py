# Create an empty dictionary. Allow 4 friends to enter their favorite language as value and use key as their names. Assume that the names are unique.

Languages = {};

name = input("Enter 1 Friend name : ")
lang = input("Enter 1 language name : ")
Languages.update({name:lang})

name = input("Enter 2 Friend name : ")
lang = input("Enter 2 language name : ")
Languages.update({name:lang})

name = input("Enter 3 Friend name : ")
lang = input("Enter 3 language name : ")
Languages.update({name:lang})

name = input("Enter 4 Friend name : ")
lang = input("Enter 4 language name : ")
Languages.update({name:lang})





print(Languages)