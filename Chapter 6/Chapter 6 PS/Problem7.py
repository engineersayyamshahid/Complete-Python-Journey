# 7. Write a program to find out whether a given post is talking about "Harry" or not.

cmd = input("Enter keyword to search in post: ").lower()

post = "Hye, Harry is good. Harry is Full Stack Developer."

if cmd in post.lower():
    print(f"Yes, the post is talking about {cmd}")
else:
    print(f"No, the post is not talking about {cmd}")
    
    
    
    
cd = input("Enter Name for checking Post of Relevent Person or not? ");
pot = "Sayyam is a Full Stack Developler.";

if cd in pot.lower():
    print(f"Yes, its {cd} Post");
else:
    print(f"Its not {cd} Post.");
    