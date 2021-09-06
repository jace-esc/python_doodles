#Purpose figure out exceptions

def value_error():
    try:
         x = int(input("Please enter a number: "))
    except ValueError:
        print("Oops!  That was no valid number.  Try again...")


value_error()