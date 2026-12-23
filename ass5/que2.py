#2. Product Inventory 
#• Create a dictionary containing product names and quantities. 
#• Allow the user to purchase products. 
#• Reduce the available quantity. 
#• Display products that are out of stock.
products={"pen":10,
          "pencil":20,
          "notebook":5,
          "books":10
          }
print(f"products={products}")

products=(input("enter the name of purchase product:"))
quantities=int(input("enter the count of purchase product:"))

if(products=='pen'):
        if 10>quantities:
         pen=10-quantities
         print(f"available quantity={pen}")
        else:
         print("products is out of stock:")

elif(products=='pencil'):
        
        if 20>quantities:
         pencil=20-quantities
         print(f"available quantity={pencil}")
        else:
              print("products is out of stock:")
              
elif(products=='notebook'):
        if 5>quantities:
         notebook=5-quantities
         print(f"available quantity={notebook}")
        else:
         print("products is out of stock:") 

elif(products=='book'):
    if 10>quantities:
        book=10-quantities
        print(f"available quantity={book}")
else:
    print("products is out of stock:")