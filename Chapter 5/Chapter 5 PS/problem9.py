# 9. Can you change the values inside a list which is contained in set S?
# s = { 8, 7, 12, "Harry", [1,2]}
# print(s)

# Can you change the values inside a list contained in a set?

# Actually, you cannot even put a list in a set.

# Example:
s = {8, 7, 12, "Harry", (1, 2)}
print(s)

# ✅ Tuple works because tuple is immutable.