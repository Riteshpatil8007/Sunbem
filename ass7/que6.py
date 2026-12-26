#Create a class Calculator with methods:
#add(a, b),subtract(a, b),multiply(a, b),divide(a, b)
class calculator:
    def __init__(self, a:int,b:int):
        self.a=a
        self.b=b
            
    def add(self,a,b):
             print(f"area={a+b}")

    def sub(self,a,b):
                     print(f"area={a-b}")    

    def mul(self,a,b):
                     print(f"area={a*b}")

    def div(self,a,b):
                     print(f"area={a/b}")
        
c1=calculator(11,2)
c1.add(c1.a,c1.b)
c1.sub(c1.a,c1.b)
c1.mul(c1.a,c1.b)
c1.div(c1.a,c1.b)
        