# PersonTest - Jason Escalante

# Robin Doe born 12/1/1999 age 20 adult
# Pat Smith born 11/3/2002 age 18 adult
# Williams born 11/25/2002 age 17 minor
# Alex Park born 10/1/2019 age 1 minor

class Person:

    def __init__(self, first_name, last_name, birth_month, birth_day, birth_year):
        self.first_name = first_name
        self.last_name = last_name
        self.month = birth_month
        self.day = birth_day
        self.year = birth_year

    def say_hello(self):
        print(self.first_name, self.last_name + " born " + str(self.month) + "/" + str(self.day) + "/" + str(self.year))


p1 = Person("Robin", "Doe", 12, 1, 1999)
p1.say_hello()
