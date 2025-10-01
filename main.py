import random

number = random.randint(1,100)

def intro():
    name = input("Please enter your name. ")
    print("Hey",name+'!',"Let's play a game! I will think of a random number between 1-100 and you have 6 trys to guess it (along with little hints).")

    if number%2 == 0:
        print("Hint: The number is even.")
    else:
        print("Hint: The number is odd.")

     

def pick():

 try:
    
    guesses=0 

    while guesses<6:

        enter = input("Enter your guess: ")
        guess = int(enter)

        if guess <= 100 and guess >= 1:
            guesses = guesses+1

            if guess < number:
                print("Your guess it too low.")
            elif guess > number:
                print("Your guess is too high.")
            elif guess == number:
                print("You guessed it!", "And it only took you",guesses,"trys!")
                break
    

        else:
            print("Please enter a number within the valid range(1-100).")

    if guess != number: 
        print("Bzzt! You ran out of trys. The number I thought of was",number)

 except ValueError:
    print("Please enter an integer.")

playagain = "yes"

while playagain == 'y'or playagain == 'yes'or playagain == 'Yes':
    intro()
    pick()

    playagain = input("Do you want to play again?")