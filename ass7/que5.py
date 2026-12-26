#Create a class 
#Student with name and marks.
#Add a method to display student details
class student:
    def __init__(self,Name:str,marks:int):
        self.name = Name
        self.marks = marks

    def print_details(self):
        print(f"Name :{self.name}")
        print(f"marks : {self.marks}")

s1=student("ritesh",22)
s1.print_details()