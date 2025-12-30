import numpy as np

def sum_digits(n):
    return sum(map(int, str(n)))


def validate():
    weights = [2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1]
    
    i=0
    my_number = []
    while i < 16:
        digit = input("Enter that digit!: ")
        add_digit = int(digit)
        my_number.append(add_digit)
        i = i + 1

    print(my_number)

    arr1 = np.array(weights)
    arr2 = np.array(my_number)

    products = np.multiply(arr1, arr2)
    print(f"Weight x Digits: {products}")

    final_products = []

    for element in products:
        if element >= 10:
            final_products.append(sum_digits(element))
        elif element < 10:
            final_products.append(int(element))


    print(f"Products List: {final_products}")

    zero_tester = int(np.sum(final_products))

    if zero_tester % 10 == 0:
        print("Credit Card is Valid!\n")
    else:
        print("Credit Card is Invalid!\n")


def valid_credit_card():
    try:
        weights = [2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1]
        digits = [3, 3, 7, 9, 5, 1, 3, 5, 6, 1, 1, 0, 8, 7, 9, 5]

        arr1 = np.array(weights)
        arr2 = np.array(digits)

        products = np.multiply(arr1, arr2)
        print(f"Weight x Digits: {products}")

        final_products = []

        for element in products:
            if element >= 10:
                final_products.append(sum_digits(element))
            elif element < 10:
                final_products.append(int(element))


        print(f"Products List: {final_products}")

        zero_tester = int(np.sum(final_products))

        if zero_tester % 10 == 0:
            print("Credit Card is Valid!\n")
        else:
            print("Credit Card is Invalid!\n")
    except:
        print("this is unfortunate")


def invalid_credit_card():
    try:
        weights = [2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1]
        digits = [2, 6, 7, 4, 5, 1, 3, 4, 6, 0, 2, 0, 8, 7, 5, 9]

        arr1 = np.array(weights)
        arr2 = np.array(digits)

        products = np.multiply(arr1, arr2)
        print(f"Weight x Digits: {products}")

        final_products = []


        for element in products:
            if element >= 10:
                final_products.append(sum_digits(element))
            elif element < 10:
                final_products.append(int(element))


        print(f"Products List: {final_products}")

        zero_tester = int(np.sum(final_products))

        if zero_tester % 10 == 0:
            print("Credit Card is Valid!\n")
        else:
            print("Credit Card is Invalid!\n")
    except:
        print("this is unfortunate")


def main():
    print("Credit Card Tester for 16 Digit Cards!")
    valid_credit_card()
    invalid_credit_card()
    validate()


if __name__=="__main__":
    main()
