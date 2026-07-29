def determine_unique_string():

    """
    Have one string and determine if it has all unique characters. Return True if it does, False otherwise.
    """

    string = input("Enter a string: ")
    char_set = list(string)

    for i in range(len(char_set)):
        for j in range(i + 1, len(char_set)):
            if char_set[i] == char_set[j]:
                return False
    return True

def determine_if_permutation():

    """
    Determine if two strings are permutations of each other.
    """

    string1 = input("Enter first string: ")
    string2 = input("Enter second string: ")

    if len(string1) != len(string2):
        return False
    if sorted(string1) == sorted(string2): 
        return True
    else:
        return False

def determine_if_permutation_using_dict():

    """
    Determine if two strings are permutations of each other using a dictionary.
    """

    string1 = input("Enter first string: ")
    string2 = input("Enter second string: ")

    if len(string1) != len(string2):
        return False

    char_count = {}

    for char in string1:
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1

    for char in string2:
        if char not in char_count or char_count[char] == 0:
            return False
        char_count[char] -= 1

    return True

def remove_whitespace(string):
    """
    Remove whitespace from a string.
    """
    return string.replace(" ", "%20")

def remove_whitespace_using_list(string):
    """
    Remove whitespace from a string using a list.
    """
    char_list = list(string)
    new_string = ""
    for char in char_list:
        if char != " ":
            new_string += char
        else:
            new_string += "%20"
    return new_string

#print(determine_unique_string())
#print(determine_if_permutation())
print(determine_if_permutation_using_dict())
print(remove_whitespace("Hello World"))
print(remove_whitespace_using_list("Hello World"))

