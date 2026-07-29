# 5. Repeat program 4 for a list of such words to be censored.

words = ["Donkey","Ganda", "Bad"] # type: ignore

with open("5.txt",) as f:
    content = f.read()
    
for word in words: 
    content = content.replace(word,"#" * len(word))
    
with open("5.txt","w") as f:
    f.write(content)
    
print(f"All occurrences of {words} have been replaced.")


