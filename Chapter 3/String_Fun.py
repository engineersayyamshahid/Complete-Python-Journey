name = "sayyam";

print(len(name));
print(name.endswith("yam"));
print(name.startswith("yam"));
print(name.upper());
print(name.lower());


# lower(), upper(), strip(), replace(), split(), join(), find(), count(), startswith(), endswith(), and f-strings.


name = "Sayyam"
age = 21

print(f"My name is {name} and I am {age} years old.")


text = "   Hello   "
print(text.strip())   # Hello


text = "I like Java"
print(text.replace("Java", "Python"))   # I like Python


text = "Apple Mango Banana"
print(text.split())   # ['Apple', 'Mango', 'Banana']

fruits = ["Apple", "Mango", "Banana"]
print(" - ".join(fruits))   # Apple - Mango - Banana


text = "apple apple mango"
print(text.count("apple"))   # 2