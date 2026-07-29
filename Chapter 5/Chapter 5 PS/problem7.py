# Create an empty dictionary. Allow 4 friends to enter their favorite language as value and use key as their names. Assume that the names are unique.

# 7. If the names of 2 friends are same; what will happen to the program in problem 6?
#  if we added two user name will same , it will change the value in second.only 1 time show in output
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