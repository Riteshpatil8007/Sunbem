#Given a list of numbers, use filter() to keep only multiples of 5.
list1 = [10, 200, 30, 40, 50, 600, 70, 80, 9, 100]
mul= lambda n : n%5==0
mul_list = list(filter(mul,list1))
print(f"list1 = {list1}")
print(f"mul_list = {mul_list}")