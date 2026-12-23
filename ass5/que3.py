#3. Student Marks Management System 
#• Store student names and their marks in a dictionary. 
#• Add new students. 
#• Search for a student. 
#• Update marks. 
#• Delete a student. 
#• Display the topper.

student={
    "ram":89,
    "sham":95,
    "satyam":90,
    "sahil":87}
print(f"student={student}")

student['ritesh']=99
print(f"all student={student}")

name=(input("enter the student name:"))

if name in student:
    print("name is founded")
else:
    print("name  is not found")

student['ritesh']=100
print(f"Updeted student={student}")

del student['ram']
print(f"after Delete a student={student} ")


