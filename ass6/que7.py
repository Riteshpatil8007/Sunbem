#Use map() to convert a list of strings to uppercase

list1=['pune','sangli','delhi','karad']
upper=lambda str: str.upper()
upper_list = list(map(upper,list1))
print(f"list1 = {list1}")
print(f"sqr_list = {upper_list}")
