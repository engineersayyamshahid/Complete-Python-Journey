# 🔹 1. add() Adds a single element to the set.
s = {1, 2, 3}
s.add(4)
print(s)

# 🔹 2. update() Adds multiple elements to the set.
s = {1, 2}
s.update([3, 4, 5])
print(s)

# 🔹 3. remove() Removes an element (error if not found).
s = {1, 2, 3}
s.remove(2)
print(s)

# 🔹 4. discard() Removes element (no error if not found).
s = {1,2,3,5}
s.discard(2);
print(s)

# 🔹 5. The pop() method is used to remove and return one random item from a set.
fruits = {"Apple", "Banana", "Mango"}

item = fruits.pop()

print(item)
print(fruits)

# 🔹 7. union()Returns all unique elements from both sets.
a = {1, 2}
b = {2, 3}
print(a.union(b))


# 🔹 8. intersection()Returns common elements.
a = {1, 2, 3}
b = {2, 3, 4}
print(a.intersection(b))


# 🔹 9. difference() Returns elements in first set but not in second.
a = {1, 2, 3}
b = {2, 3}
print(a.difference(b))