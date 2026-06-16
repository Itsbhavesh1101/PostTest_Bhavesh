#Q8
import json
import os

with open("employees.txt", "w") as f:
    f.write("Aman 30000\n")
    f.write("Riya 35000\n")
    f.write("Ayushi 40000\n")
    f.write("Rohan 32000\n")
    f.write("Priya 45000\n")

with open("employees.txt", "r") as f:
    print(f.read())

with open("employees.txt", "a") as f:
    f.write("Anjali 38000\n")
    f.write("Rahul 42000\n")

with open("employees.txt", "r") as f:
    print(f.read())

print(os.path.exists("employees.txt"))

os.remove("employees.txt")


#Q9
import json

students = [
    {"name":"Ayushi","age":20,"city":"Bhopal","course":"BTech","marks":85},
    {"name":"Riya","age":21,"city":"Indore","course":"BCA","marks":75},
    {"name":"Rohan","age":22,"city":"Delhi","course":"MCA","marks":65},
    {"name":"Aman","age":20,"city":"Mumbai","course":"BTech","marks":90}
]

with open("students.json","w") as f:
    json.dump(students,f,indent=4)

with open("students.json","r") as f:
    data = json.load(f)

for student in data:
    if student["marks"] > 70:
        print(student)

print("Total Students:", len(data))