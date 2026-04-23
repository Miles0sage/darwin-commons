def return_something(someint):
    if someint > 5:
        return someint
    else: # Explicitly return an integer for the 'else' branch
        return 0 # Provide a default integer value to prevent NoneType

y = return_something(2)
y.real()
