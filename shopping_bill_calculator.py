def shopping_bill():                 # create function
    items = [100, 200, 300]          # store prices
    total = 0                        # Initial total
    for price in items:              # read each price
        total += price               # add price to total
    print("Total Bill:", total)      # display bill
shopping_bill()                      # call function