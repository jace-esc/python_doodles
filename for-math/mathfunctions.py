class MathFunctions():
    def Multiply(number1, number2):
        new_number = number1 * number2
        return new_number

    def Addition(number1, number2):
        new_number = number1 + number2
        return new_number

    def Subtract(number1, number2):
        new_number = number1 - number2
        return new_number

    def Divide(number1, number2):
        new_number = number1 / number2
        return new_number

    def Modulo(number1, number2):
        new_number = number1 % number2
        return new_number


def main():
    print("Program started.")

    operation_input = input("Which operation?Type the number: Add(1), Subtract(2), Multiply(3), Divide(4), or Modulo(5): ")
    operation_number_choice = int(operation_input)

    if (operation_number_choice == 1):
        add_input_1 = input("Enter your first number to be added: ")
        number_1 = int(add_input_1)
        add_input_2 = input("Enter your second number to be added: ")
        number_2 = int(add_input_2)

        output = MathFunctions.Addition(number_1, number_2)
        calculationString = str(output)
        print("equals " + calculationString)
    elif (operation_number_choice == 2):
        sub_input_1 = input("Enter your first number to be subtracted: ")
        number_1 = int(sub_input_1)
        sub_input_2 = input("Enter your second number to be subtracted: ")
        number_2 = int(sub_input_2)

        output = MathFunctions.Subtract(number_1, number_2)
        calculationString = str(output)
        print("equals " + calculationString)
    elif(operation_number_choice == 3):
        multiply_input_1 = input("Enter your first number to be multiplied: ")
        number_1 = int(multiply_input_1)
        multiply_input_2 = input("Enter your second number to be multiplied: ")
        number_2 = int(multiply_input_2)

        output = MathFunctions.Multiply(number_1, number_2)
        calculationString = str(output)
        print("equals " + calculationString)
    elif(operation_number_choice == 4):
        divide_input_1 = input("Enter your first number to be divided: ")
        number_1 = int(divide_input_1)
        divide_input_2 = input("Enter your second number to be divided: ")
        number_2 = int(divide_input_2)
        
        output = MathFunctions.Divide(number_1, number_2)
        calculationString = str(output)
        print("equals " + calculationString)
    elif(operation_number_choice == 5):
        mod_input_1 = input("Enter your first number to be modulo'd: ")
        number_1 = int(mod_input_1)
        mod_input_2 = input("Enter your second number to be modulo'd: ")
        number_2 = int(mod_input_2)
        
        output = MathFunctions.Modulo(number_1, number_2)
        calculationString = str(output)
        print("equals " + calculationString)
    else:
        print("Try Again")

    

if __name__=="__main__":
    main()
