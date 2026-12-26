#Create a class Author with name.
#Create a class Book that has an Author object.
#Display book and author details
class Author:
    def __init__(self,name:str):
        self.name=name
    def  print_details(self):
        print(f"name is :{self.name}")  


class Book(Author):
    def __init__(self,book:str):
        super().__init__(Author)
        self.book=book

    def  print_details(self):
        super(). print_details()  
        print(f"book is :{self.book}")    


b1=Book("ram","c")
b1.print_details()

        
        

