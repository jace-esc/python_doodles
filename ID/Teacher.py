#   Does teacher stuff
import random

from ID.Person import Person

class Teacher(Person):

    def teacher_info(self):
        teacherID = random.randint(0,10)
        teacherDepartment = "History"
        Person.info_string()
        print("hello")


def teacher_info():
    pass


teacher_info()

