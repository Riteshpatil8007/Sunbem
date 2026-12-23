#Given a list of temperatures in Celsius, use map() to convert them to Fahrenheit
#Formula: F = (C × 9/5) + 32

list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
temp = lambda n :(n * 9/5) + 32
temp_list = list(map(temp,list1))
print(f"list1 = {list1}")
print(f"temp_list = {temp_list}")
