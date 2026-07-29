# An exception is an error that occurs while a program is running. If an exception is not handled, the program stops immediately.
# Exception Handling allows us to catch and handle errors so the program continues running
try:
    a = int(input("Enter a number: "))
    print(a)

except Exception as e:
    print(e)
    
print("End")