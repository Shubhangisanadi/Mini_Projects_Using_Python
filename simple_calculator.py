def calculator(a, b):                    # create function
    print("1. Addition")
    print("2. Subtraction")
    print("4. Multiplication")
    print("4. Division")

    choice = input("Enter choice: ")    # take choice
    if choice == "1":                   # Addition
        print(a + b)
    elif choice == "2":                 # subtraction
        print(a - b)
    elif choice == "3":                 # multiplication
        print(a * b)
    elif choice == "4":                 # division
        if b != 0:
            print(a / b)
        else:                
            print("Cannot divide by zero")
    else:                               # Invalid choice
        print("Invalid choice")
calculator(20, 10)                      # function call