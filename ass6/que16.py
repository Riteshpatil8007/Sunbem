#Use filter() to remove empty strings from a list

list1=['pune','sangli','','delhi','karad']
rem=lambda str1: len(str1)>0
rem_list = list(filter(rem,list1))
print(f"list1 = {list1}")
print(f"gre_list = {rem_list}")
