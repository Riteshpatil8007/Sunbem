#Use map() to convert a list of integers into a list of strings
list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
str1 = lambda n : str(n)
str1_list = list(map(str1,list1))
print(f"list1 = {list1}")
print(f"str1_list = {str1_list}")

