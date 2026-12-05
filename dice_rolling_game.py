import random                                     # import random module
playing = True                                    # Game start
while playing:                                    # Run game continuously
    choice = input("Roll dice? (y/n): ").lower()  # Ask user
    if choice == "y":                             # If user says yes
        dice = random.randint(1, 6)               # Generate dice number
        print("Dice:", dice)                      # display result
    elif choice == "n":                           # if user says no
        print("Thanks for playing!")
        playing = False                           # stop game
    else:                                         # invalid input
        print("Invalid choice!")


