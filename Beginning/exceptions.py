#   Purpose figure out exceptions

def value_error():
    try:
         x = int(input("Please enter a number: "))
    except ValueError:
        print("Oops!  That was no valid number.  Try again...")

def zero_error():
    try:
        print("Solving x = 1/0")
        x = 1/0
    except ZeroDivisionError:
        print("Oops you CAN'T DIVIDE BY 0")

#   Develop Error Selection Process

value_error()

zero_error()
