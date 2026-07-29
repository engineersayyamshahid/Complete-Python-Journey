# Write a python program to print yes when the user entered by the user is greater than or equal to 18.






Number = int(input("Enter number for checking is Greater than 18 or Not. "));

if(Number>18):
    print("Yes number is Greater than 18 : ", Number);
elif(Number>=18):
    print("Yes number is Equal To 18 : ", Number);
elif(Number<0):
    print("Please Enter Number Greater than 1.");
else:
    print("No Number is Less Than 18 : ", Number);