print("--- Enter Marks of Student Obtained ---")
mark=int(input("Enter subject  marks :"))
print(f"marks={mark}")

def result():
    if mark>=90:
        print("Grade Obtained - 'A'")
    elif mark>=75 and mark<=89:
        print("Grade Obtained - 'B'")
    elif mark>=50 and mark<=74:
        print("Grade Obtained - 'C'")
    else: 
        mark>=50
        print("Grade Obtained - 'f'")
result()