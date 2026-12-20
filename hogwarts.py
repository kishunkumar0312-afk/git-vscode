
#we printed all the data using for loop in list and dictioanry which we called len and dict in python
students =[
    {"name": "Hermione", "house": "Gryffindor", "patronus": "Otter"},
    {"name": "Harry", "house": "Gryffindor", "patronus": "Stag"},
    {"name": "Ron", "house": "Gryffindor", "patronus": "Jack Russell terrier"},
    {"name": "Draco", "house": "Slytherin", "patronus": None}
]

for student in students:
    print(student["name"], student["house"], student["patronus"], sep=", ")










# to print list with two items 
""" students = {
    "Hermione": "Gryffindor", 
    "Harry": "Gryffindor", 
    "Ron": "Gryffindor",
    "Draco": "Slytherin",

}
for student in students:
    print(student, students[student], sep=", ") """







# to print student names serial wise using for loop
""" students = ["Harry", "Hermione", "Ron", "Draco"]

for i in range(len(students)):
    print(i + 1, students[i]) #to print the student names with their respective numbers

    
 """