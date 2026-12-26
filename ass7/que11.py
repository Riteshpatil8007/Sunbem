#Create a class Engine
# with attribute power.
#Create a class Car
# that has an Engine object.
#Display car and engine details

class Engine():
    def __init__(self,power):
        self.power=power
    def print_details(self):
          print(f"power is :{self.power}")
             

class car(Engine):
    def __init__(self,brand:str,engin:int):
          super().__init__(Engine)
          self.brand=brand
          self.ehgin=engin

    def print_details(self):
            print(f"power is:{self.power}")
            print(f"brand is:{self.brand}")
            
e1=Engine("150 cc")
e1.print_details()
c1=car("pulsdor",150)
c1.print_details()
                  