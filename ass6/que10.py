#Given a list of prices, use map() to apply a 10% discount to each price
list1 = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
price = lambda n : n +(n*0.10)
price_list = list(map(price,list1))
print(f"list1 = {list1}")
print(f"sqr_list = {price_list}")
