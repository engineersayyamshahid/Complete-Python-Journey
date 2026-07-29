# With Statement is used in file for 

f = open("withfile.txt")
print(f.read())
f.close()

# This same can be written using with statement like this:

with open("withfile.txt") as f:
    print(f.read())

#  you dont have to explicitly close the file

# with open("withfile.txt","w") as f:
#     print(f.write("Hello ,SAYYAM"))



cmd = input("Enter word " )
pt = "harry is good person"

if cmd in pt.lower():
    print(f"Yes, its {cmd} post")
else:
    print(f"Not, {cmd} Post")