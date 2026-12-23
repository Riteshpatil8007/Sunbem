#Given a list of strings, use filter()
#  to keep only strings with length greater than 4

list1=['pune','sangli','delhi','karad']
gre=lambda str1: len(str1)>4
gre_list = list(filter(gre,list1))
print(f"list1 = {list1}")
print(f"gre_list = {gre_list}")
