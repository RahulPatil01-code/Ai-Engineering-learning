# .setdefault get values or insert default value. 

students = {
    # "Name" : "Rahul",
    # "Age" : 22,
    # "Course" : "MCA"
}

students.setdefault("Course","MCA")
print(students)