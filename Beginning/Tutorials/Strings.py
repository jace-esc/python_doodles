#Note: functions = methods

my_message = """bobby's hello world
was a good cartoon from the 1990s"""

other_message = "bobby's hello world"

new_message = other_message.replace('hello', 'hell')

even_newer_message = other_message + " " + new_message

formatted_message = "{}, {}! Welcome!".format(other_message, new_message)
formatted_message_2 = f"{other_message}, {new_message.upper()}! Welcome!"

print(my_message)

print(other_message)
print(len(other_message))
print(other_message[0])
print(other_message[18])
print(other_message[0:19])
print(other_message[:19])
print(other_message[8:])
print(other_message.lower())
print(other_message.upper())
print(other_message.count('hello'))
print(other_message.count('l'))
print(other_message.find('w'))

print(new_message)

print(even_newer_message)

print(formatted_message)

print(formatted_message_2)

print(dir(formatted_message_2))
print(help(str))
print(help(str.lower))
