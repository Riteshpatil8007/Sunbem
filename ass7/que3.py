class rectangle:
    def __init__(self,length:int, breadth:int):
      self.length=length
      self.breadth=breadth

    def print_details(self):
            print(f"length :{self.length}")
            print(f"breadth : {self.breadth}")
    

    def area(self):
     print(f"area={self.length*self.breadth}")

        
r1=rectangle(12,22)
r1.print_details()
r1.area()

 
        
       