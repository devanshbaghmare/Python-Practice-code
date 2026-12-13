import random
print("==========================")
print("!! Number Guessing Game !!")
print("==========================")

guess = random.randint(1,100)
guess1= random.randint(1,50)
guess2 = random.randint(1,500)
attempt = 0

print("Choose difficulty level :")
print("1. Easy")
print("2. medium")
print("3. Hard")
choice = int(input("Tell your Choice 1,2 or 3 :"))

if choice == 1:   
    while(attempt<10):
        try:
            num = int(input("Enter one number between 1 to 50: ")) 
            if num < 1 or num > 100:
                print("please enter number in range 1 - 50 \n")

            else:
                attempt += 1
                if num > guess1:
                    print("Too high! enter smaller number\n")

                elif num < guess1:
                    print("Too Low! enter greater number\n")

                elif num == guess1:
                    print("congratulations you guess correct")
                    print("Attempt :",attempt ,end=" ")
                    break
            if attempt ==10:
                print("Game over")
                print(f"Correct number is : {guess1}")

        except ValueError:
            print("please enter valid number")
    
if choice == 2:   
    while(attempt<7):
        try:
            num = int(input("Enter one number between 1 to 100 : ")) 
            if num < 1 or num > 100:
                print("please enter number in range 1 - 100 \n")

            else:
                attempt += 1
                if num > guess:
                    print("Too high! enter smaller number\n")

                elif num < guess:
                    print("Too Low! enter greater number\n")

                elif num == guess:
                    print("congratulations you guess correct")
                    print("Attempt :",attempt ,end=" ")
                    break
            if attempt ==7:
                print("Game over")
                print(f"Correct number is : {guess}")

        except ValueError:
            print("please enter valid number")


if choice == 3:   
    while(attempt<5):
        try:
            num = int(input("Enter one number between 1 to 500 : ")) 
            if num < 1 or num > 500:
                print("please enter number in range 1 - 500 \n")

            else:
                attempt += 1
                if num > guess2:
                    print("Too high! enter smaller number\n")

                elif num < guess2:
                    print("Too Low! enter greater number\n")

                elif num == guess2:
                    print("congratulations you guess correct")
                    print("Attempt :",attempt ,end=" ")
                    break
            if attempt ==5:
                print("Game over")
                print(f"Correct number is : {guess2}")

        except ValueError:
            print("please enter valid number")
