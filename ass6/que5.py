#Use map()to find the length of each string in a list of name
list1=['pune','sangli','delhi','karad']
leng=lambda str:len(str)
leng_list = list(map(leng,list1))
print(f"list1 = {list1}")
print(f"sqr_list = {leng_list}")
