name=input("Enter student name :")
marks=int(input("Enter students marks :"))

def student_result(name, marks):
    if marks>=40:
        print("Student Passed.")
    else:
        print("Student FAILED.")

student_result(name, marks);
