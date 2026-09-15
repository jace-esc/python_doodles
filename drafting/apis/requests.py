import requests

"""
I AM !!!!
"""
# Not a first name still I AM!
first_name: str = "I AM"
last_name: str = """
EBBELAAR !!!
"""
full_name = first_name + last_name
welcome_message = f"Hello, {last_name}!"
print(welcome_message)

dashes = "-" * 15
print(dashes)
print(len(dashes))


total_lie_margin: int = 10 - 7
age = input("What is your age? ")
actual_age = int(age) - total_lie_margin

is_request_successful = False
reply = requests.get("https://api.github.com")
if reply.status_code == 200:
    is_request_successful = True
    print("Request was successful!")
    print(reply.status_code)

if actual_age >= 18 and is_request_successful:
    print(f"At least you're old enough to vote, you're {actual_age}, you're old as hell!")
print(actual_age)

