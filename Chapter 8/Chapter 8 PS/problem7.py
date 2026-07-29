# Write a python fuction to remove a given word from the list and strip it at the same time.

def rem(l, word):
    n = []
    for item in l:
        if item.strip() != word:
            n.append(item.strip())
    return n

l = ["Ali", "Sham", "Sami", "an"]

print(rem(l, "an"))