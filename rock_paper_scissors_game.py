import random                                                # import random module
options = ["rock", "paper", "scissors"]                      # available choices
computer = random.choice(options)                            # computer selects choice
user = input("Enter rock, paper or scissors: ").lower()      # user input
print("Computer:", computer)                                 # show computer choice
if user not in options:                                      # check valid input
    print("Invalid choice!")
elif user == computer:                                       # check draw
    print("Match Draw!")
elif(user == "rock" and computer == "scissors") or \
    (user == "paper" and computer == "rock") or \
    (user == "scissors" and computer == "paper"):
    print("You Win!")                                        # user wins
else:
    print("Computer Wins!")                                  # computer wins
    