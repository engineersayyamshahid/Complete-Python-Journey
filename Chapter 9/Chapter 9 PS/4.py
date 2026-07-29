# 4. A file contains a word "Donkey" multiple times. You need to write a program which replace this word with ##### by updating the same file.

# Donkey is an animal.
# I saw a Donkey yesterday.
# The Donkey was running.

with open("4.txt",) as f:
    content = f.read()
    
    content = content.replace("Donkey","#####")
    
with open("4.txt","w") as f:
    f.write(content)
    
print("All occurrences of 'Donkey' have been replaced.")


