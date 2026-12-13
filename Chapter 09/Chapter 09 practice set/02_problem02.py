#write a game() function in a pragram lets a user play a game and returns
# the score  as an interger  . you need to read a file 'Hi-score.txt'
#  which is either blank or contains the previous Hi-score,
#you need to write a program to update the Hi-score 
# whenever the game()function breaks the Hi-score.
import random
def game():
    print("you are playing the game ..")
    score = random.randint(1,62)
    print(f"your score is : {score}")
    return score

score = game()

with open("hiscore.txt") as f:
    hiscore = f.read()
if(hiscore!=""):
    hiscore = int(hiscore)
else:
    hiscore = 0

if score > hiscore:
    print("congratulations! New High Score ")
    with open("hiscore.txt","w") as f:
        f.write(str(score))
else:
    print(f" High Score remains:{hiscore}")


    
        

    