# File is used to store data permanently in disk

# RAM is volatile memory
# HDD/SDD is non volatile memory

f = open("file.txt")
data = f.read()
print(data)
f.close()



# print("\n\n")

f = open("myfile.txt","r")
data = f.readlines()
# data = f.readline()
print(data)