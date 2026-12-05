score = 0                                            # Initial score
answer = input("What is the capital of India? ")     # ask question
if answer.lower() == "dheli":                        # check answer
    print("Correct!")
    score += 1                                       #Increase score 
else:
    print("Wrong answer!")
answer = input("What is 5 + 5? ")                    # second question
if answer == "10":                                   # check answer
    print("Correct!")
    print("Your Score:", score)                      # display score