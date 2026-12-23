#4. Unique Student Attendance 
#• Create two sets representing students attending classes on 
#Monday and Tuesday. 
#• Find students who attended both days. 
#• Find students who attended only Monday. 
#• Find students who attended only Tuesday.

monday={
    "ram","sham","satyam"}
print(f"monday={monday}")

tuesday={
    "ram","satyam","sahil"}
print(f"tuesday={tuesday}")

print(f"student present on both day={monday.intersection(tuesday)}")

print(f"student prsesnt on only monday={monday.difference(tuesday)} ")

print(f"student prsesnt on only tuesday={tuesday.difference(monday)} ")