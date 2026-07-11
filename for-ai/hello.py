import requests

print("Hello World!")
print("I AM!")

reply = requests.get("https://api.github.com")
print(reply.status_code)