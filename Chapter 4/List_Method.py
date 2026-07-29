# Python lists are containers to store af values of any data type.

friends = ["apple","oragne","bakar",7,True,6.2,"Ali"];

print(friends);

# Append
friends.append("ahmed"); # added this value at the last of list
print(friends);

# Sort
numbers = [3,23,1,4,3,2,5];
numbers.sort();
print(numbers);

# Reverse
numbers.reverse();
print(numbers);

# Insert
numbers.insert(2,333);  # added 333 at 2 index
print(numbers);

# pop delete value
numbers.pop(3);
print(numbers)

# remove
numbers.remove(333);
print(numbers)
