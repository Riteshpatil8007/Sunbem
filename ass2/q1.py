def show_details():
    name=input("Enter Name :")
    age=int(input("Enter Age :"))
    city=input("Enter City :")

    print(f"Name :{name} , Age :{age} , City :{city}")

    if age<18:
        print("Minor")
    elif age>18 and age<59:
        print("Adult")
    else:
        print("Senior Citizen")

    upper=city.upper()
    print(f"{upper}")
show_details()