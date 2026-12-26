#Create a class Book
# with title and author.
#Add a method to display book details.
class book:
    def __init__(self,title:str,author:str):
        self.title = title
        self.author = author

    def print_details(self):
        print(f"title is:{self.title}")
        print(f"author is : {self.author}")

p1=book("c program ","jhon")
p1.print_details()

    