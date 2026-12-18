
s1=int(input("Enter side 1 :"))
print(f"side1{s1}")
s2=int(input("Enter side 2 :"))
print(f"side2{s2}")
s3=int(input("Enter side 3 :"))
print(f"side3{s3}")

def area():
    if s1+s2+s3==180:
        print(f"triangle is valid")
    else:
        print(f"triangle is not valid")
  
area()