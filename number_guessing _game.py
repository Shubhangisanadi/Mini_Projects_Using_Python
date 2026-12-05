import random                                  # Generate random number

number = random.randint(1, 10)                 # Select number between 1 to 10
while True:                                    # Repeate the game
    guess = int(input("Guess the number: "))   # Take user input
    if guess == number:                        # check correct number
        print("Correct Guess!")
        break                                  # Stop the loop
    elif guess < number:                       # check number is smaller
        print("Too Low!")
    else:                                      # If number is greater
        print("Too High!")