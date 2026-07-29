
    # The finally block is used with try and except. It always executes, whether an exception occurs or not.
# It is commonly used to close files, release resources, or perform cleanup tasks.
def main():
    try:
    
        a= int(input("Hye, Enter a number: "))
        print(a)
        return
    
    except Exception as e:
        print(e)
        return
    
    finally:
        print("Hy,I am inside finally")

main()