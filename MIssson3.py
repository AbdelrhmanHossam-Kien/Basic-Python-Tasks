import random
the_choice="y"
current_score=0
rounds=0
won=0
print("Welcome player\n")
while(the_choice == "y"):
    secret_number= int(random.randint(1,100))
    print("\ni'm thinking of number from 1 to 100\n")
    print("You have 6 attempts to guess it\n")
    no_guesses=0
    points=0
    rounds+=1
    for i in range(1,7):
        print(f"Attempt {i}/6 ")
        the_guess=int(input("Enter your guess:"))
        if i == 6 and the_guess != secret_number:
            print("you have reached the limit!")
            print(f"the secret number is:{secret_number}""\n")
            print("\n"F"Guesses remaining:0")
            print(f"Multiplier: x1")
            print(f"points earned: 0""\n")
            break
        
        if abs(the_guess - secret_number) >= 5:
            if secret_number > the_guess:
                print("Too low")
            elif the_guess > secret_number:
                print("Too high")
        elif abs(the_guess - secret_number) <= 5:
            if secret_number > the_guess:
                print("Higher")
            elif the_guess > secret_number:
                print("Lower")
            else: 
                print('''Congratulations!
You guessed the number''')
                won+=1
                no_guesses=6-i
                points=1+no_guesses
                current_score+=points
                print("\n"F"Guesses remaining:{no_guesses}")
                print(f"Multiplier: x{points}")
                print(f"points earned: {points}""\n")
                break
            
    print("\n"f"Current score:{current_score}""\n")
    the_choice=input("Play another round? (y/n):")

print("\n"f"Rounds played:{rounds}")
print(f"Rounds Won:{won}")
print(f"Final score:{current_score}")
