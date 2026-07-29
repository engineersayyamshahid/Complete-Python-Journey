# The enumerate() function is used to loop through a sequence (like a list, tuple, or string) while getting both the index and the value at the same time.

# fruits = ["Apple", "Banana", "Mango"]

# index = 0

# for fruit in fruits:
#     print(index, fruit)
#     index += 1


    
fruits = ["Apple", "Banana", "Mango"]

for index, fruit in enumerate(fruits):
    print(index, fruit)