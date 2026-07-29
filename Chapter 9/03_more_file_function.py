f = open("file.txt")

# lines = f.readlines()  
# print(lines,type(lines))
# print(len(lines))

# Read the file lines one by one
# line1 = f.readline()
# print(line1, type(line1))
# line2 = f.readline()
# print(line2, type(line2))
# line3 = f.readline()
# print(line3, type(line3))

# by loop
f = open("myfile.txt")
line = f.readline()
while(line != ""):
    print(line)
    line = f.readline()

f.close()
