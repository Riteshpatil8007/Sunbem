age=int(input("Enter age of the Voter :"))

def vote():
    if age<18:
        print("Sorry, You are not Eligible for Voting")
        print(f"      Wait for more {18-age} years")
    else:
        print("Eligible for Voting..!")
vote()       