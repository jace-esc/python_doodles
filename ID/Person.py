#   PersonTest - Jason Escalante

#   Robin Doe born 12/1/1999 age 20 adult X
#   Pat Smith born 11/3/2002 age 18 adult
#   Tyler Williams born 11/25/2002 age 17 minor
#   Alex Park born 10/1/2019 age 1 minor

class Person:

    def __init__(self, first_name, last_name, birth_month, birth_day, birth_year):
        self.first_name = first_name
        self.last_name = last_name
        self.month = birth_month
        self.day = birth_day
        self.year = birth_year

    def info_string(self):
        current_year = 2021
        age = current_year - self.year
        if age >= 18:
            life_stage = "adult"
        if age < 18:
            life_stage = "minor"
        print(self.first_name, self.last_name + " born " + str(self.month) + "/" + str(self.day) + "/" +
              str(self.year) + " age " + str(age) + " " + life_stage)


p1 = Person("Robin", "Doe", 12, 1, 1999)
p1.info_string()
p2 = Person("Pat", "Smith", 11, 3, 2002)
p2.info_string()
p3 = Person("Tyler", "Williams", 11, 25, 2002)
p3.info_string()
p4 = Person("Alex", "Park", 10, 9, 2019)
p4.info_string()
