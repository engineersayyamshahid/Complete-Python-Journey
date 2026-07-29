# Append mode in file is adding data at the end of file.

string = "\n Hallo, Das Wetter ist sehr schon"

f = open("file.txt","a")
f.write(string)

f.close()
