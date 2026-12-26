class Person:
    def __init__(self,Name:str,Age:int):
        self.name = Name
        self.age = Age

    def print_details(self):
        print(f"Name :{self.name}")
        print(f"Age : {self.age}")

p1=Person("ritesh",22)
p1.print_details()

    