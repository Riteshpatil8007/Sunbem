#Given a list of numbers, use 
#filter() to select numbers greater than 10, then use 
#map() to double them

list1 = [10, 2, 30, 40, 50, 600, 7, 80, 9, 100]
gre= lambda n : n>10
gre_list = list(filter(gre,list1))
print(f"list1 = {list1}")
print(f"sqr_list = {gre_list}")

sqr = lambda n : n * 2
sqr_list = list(map(sqr,gre_list))

print(f"sqr_list = {sqr_list}")
