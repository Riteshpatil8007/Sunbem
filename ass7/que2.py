class car:
    def __init__(self,brand:str,model:int):
     self.brand=brand
     self.model=model

    def print_details(self):
        print(f"Name :{self.brand}")
        print(f"model : {self.model}")

c1=car("tata",2012)
c1.print_details()             
        