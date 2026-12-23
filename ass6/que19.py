#From a list of strings, use 
#filter() to select strings longer than 3 characters, then use 
#map() to convertthem to uppercase

list1=['pune','sangli','del','karad']
gre=lambda str1: len(str1)>3
gre_list = list(filter(gre,list1))
print(f"list1 = {list1}")
print(f"gre_list = {gre_list}")

upper=lambda gre_list: gre_list.upper()
upper_list = list(map(upper,gre_list))
print(f"sqr_list = {upper_list}")

