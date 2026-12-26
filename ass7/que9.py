#Create a class Counter
# with a value starting at 0.
#Add methods to:increment&decrement
#display value
class counter:
    def __init__(self):
        self.a=0

    def  increment(self):
          self.a=self.a+1
          print(f"increment count={self.a}")

    def  decrement(self):
           self.a=self.a-1
           print(f"decrement count is={self.a}")

    def print_details(self):
            print(f" a:{self.a}")       

c1=counter()
c1.increment()                
c1.decrement()        
c1.print_details()          
        