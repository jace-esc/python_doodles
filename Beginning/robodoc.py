#   Prompt user to input temperature and output diagnosis in response
#   Variables: String header, int userTemp

import sys

header = "RoboDoc - Jason Escalante"


def patientTemperature ():
    print("\n" + header + "\n")
    userTemp = float(input("What is the patient's temperature?: "))
    try:
        degrees = float(userTemp)
    except ValueError:
        print("Please try again, enter a float")
        sys.exit(1)
    if 96 >= userTemp:
        print("May be cause for concern: hypothermia.")
    if 96.0 < userTemp < 99.6:
        print("The patient has no fever")
    if 99.6 <= userTemp < 102.0:
        print("The patient has a low-grade fever")
    if 102.0 <= userTemp < 104.0:
        print("The patient has a high-grade fever")
    if userTemp >= 104.0:
        print("The patient has a dangerous fever")


patientTemperature()
