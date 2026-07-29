# CHAPTER 9 - PRACTICE SET
# 1. Write a program to read the text from a given file 'poems.txt' and find out whether it contains the word 'twinkle'. I

f = open("1.txt")
line = f.readline()
while line != "":
    if(line.find("twinkle")):
        print("Founded")
        break
    else:
        print("Not Founded")
f.close()


f = open("1.py")
content = f.read()
if ("twinkle" in content):
    print("The word twinkle is present in the content")
else:
    print("The word twinkle is not  present in the content")
    
f.close()
    
# f = open("1.txt")
# line = f.readline()
# while line != "":
#     if(line.find("twinkle")):
#         print("Founded")
#         break
#     print(line)
#     line = f.readline()
# else:
#     print("Not Founded")
    

# f.close()