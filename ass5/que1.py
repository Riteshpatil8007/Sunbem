#1. Student Information 
#• Create a dictionary containing a student's name, age, roll 
#number, and marks. 
#• Display all the details. 
#• Update the student's marks. 
#• Add a new key called grade.

student={
    "name":"ram",
    "age":21,
    "roll_no":104,
    "marks":87}
print(f"student={student}")

student['marks']=91
print(f"Updeted student={student}")

student['grade']='A'
print(f"Updeted student={student}")