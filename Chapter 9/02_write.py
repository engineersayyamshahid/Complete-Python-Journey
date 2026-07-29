#  How to write into File


# st = input("Enter Your Qoute for store in to File :")

# f = open("myfile.txt" , "w")
# f.write(st)
# f.close()


st = input("Enter Your Qoute for store in to File :")

f = open("myfile.txt" , "a")
f.write(st)
print("\n\n")
f.close()



# st = input("Enter Your Quote for store i File. ")
# quote = "Try again and again"

# f = open("myfile.txt","w")
# f.write(quote+"\n")
# f.write(st)
# f.close()