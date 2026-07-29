# Conditional Statement: Performing Task on the base of condition.

# If else Statement and Elif Statement.
a = int(input("Enter Your Age : "));

if(a>18):
    print("You can cast a Vote.")
elif(a<0):
     print("Enter Valid Age. ")   
else:
    print("You cannot cast a Vote.")
    
print("End of Program");


a = int(input("Enter a number to check student grade ?"))

if(a>90 and a<100):
    print("A Grade")
elif(a>80 and a<90):
    print("B Grade")
elif(a>70 and a<80):
    print("C Grade")
elif(a>60 and a<70):
    print("D Grade")
else:
    print("Fail")