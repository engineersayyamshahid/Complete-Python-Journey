# 2. The game() function in a program lets a user play a game and returns the score as an integer. You need to read a file 'Hi-score.txt' which is either blank or contains the previous Hi-score. You need to write a program to update the Hi-score whenever the game() function breaks the Hi-score.

import random 

def game():
    print("You are Playing Game...")
    score = random.randint(1,62)
    #Fetch the highscore
    with open("2.txt") as f:
        highscore = f.read()
        if(highscore !=""):
            highscore = int(highscore) 
        else:
            highscore = 0
        
    print(f"Your Score : {score}" )
    
    if(score > highscore):
        # Write this high score to write file
        with open("2.txt","w") as f:
            f.write(str(score))
            
    return score

game()