# .copy() method make a shallow copy of dict. 

students = {
    "Name" : "Rahul",
    "Age" : 25,
    "Course" : "MCA"
}

print(type(students))
stud = students.copy()
print(stud)