#Create a class Circle with radius.
#Add a method to calculate the area
class circle:
    def __init__(self,radius:float):
      self.radius=radius

    def print_details(self):
            print(f"radius :{self.radius}")
          
    

    def area(self):
     print(f"area={3.14*self.radius*self.radius}")

        
c1=circle(11.5)
c1.print_details()
c1.area()