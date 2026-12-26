#Create a class 
#Temperature with a Celsius value.
#Add a method to convert it to Fahrenheit

class temperature:
    def __init__(self,celsius:int):
        self.celsius = celsius

   

    def print_details(self):
        print(f" celsius :{self.celsius}")

    def  Fahrenheit(self):
            print(f"fahrenheit is= {(self.celsius*1.8)+32}")   
      

t1=temperature(22)
t1.print_details()
t1.Fahrenheit()