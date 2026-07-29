# 8. If languages of two friends are same; what will happen to the program in problem 6?
# Its doest any issue, two friends have same languages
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