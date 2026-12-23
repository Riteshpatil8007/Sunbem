#7.Create a set containing the squares of numbers from 1 to 10. 
set=set()
for i in range(0,10,1):
    i=i**2
    set.add(i)
print(f"squeres is={set}")    