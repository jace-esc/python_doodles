import numpy as np

def sum_digits(n):
    return sum(map(int, str(n)))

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
        print("Credit Card is Valid!")
    else:
        print("Credit Card is Invalid!")
except:
    print("this is unfortunate")
