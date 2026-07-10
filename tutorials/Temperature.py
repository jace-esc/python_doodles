#   Take user input and perform basic math operations to implement temperature conversions.
#   Double Variables: Celsius, Fahrenheit, Kelvin, Delisle, Romer
#   String Variables: Header
#   Print Statements: Reading & Type of reading = Converted Reading & Converted Type of Reading
#   User Input: Types of reading & the reading & Another one
#   Side Note: Repeat until
import sys

header = "Temperature - Jason Escalante"
celsius = 0
kelvin = 0
delisle = 0
romer = 0

def temperature():
    print("\n" + header + "\n")
    userDegrees = float(input("Enter the degrees in Fahrenheit: "))
    userMeasure = input("Enter the type of measurement(c, k, d, r): ")
    try:
        degrees = float(userDegrees)
    except ValueError:
        print("Try an int next time")
        sys.exit(1)
    if userMeasure == "c":
        measurement = (degrees - 32) * (5 / 9)
    elif userMeasure == "k":
        measurement = degrees + 273.15
    elif userMeasure == "d":
        measurement = (100 - degrees) * (3 / 2)
    elif userMeasure == "r":
        measurement = (degrees - 32) * (7 / 24) + 7.5
    else:
        print("Choose c, k, d, or r. Please try again.")
        sys.exit(1)
    print(measurement)


temperature()

#   userContinue = input("Continue? Y or N")

