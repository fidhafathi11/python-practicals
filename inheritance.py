class Student:

    def __init__(self, name):
        self.name = name

    def display(self):
        print("My name is", self.name)

obj = Student("Fathima")

obj.display()