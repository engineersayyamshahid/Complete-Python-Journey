# 1. dict.keys()
# Returns all keys in the dictionary.

d = {"name": "Ali", "age": 20}
print(d.keys())

# 2. dict.values()
# Returns all values.
print(d.values())

# 3. dict.items()
# Returns key-value pairs as tuples.
print(d.items())


# 4. dict.get(key)
# Returns value of a key (safe way, no error if key missing).
print(d.get("name"))
print(d.get("city"))  # None
print(d["name"])  # None

# 5. dict.pop(key)
# Removes key and returns its value.
print(d.pop("age"))


# 6. dict.popitem()
# Removes last inserted item.
print(d.popitem())