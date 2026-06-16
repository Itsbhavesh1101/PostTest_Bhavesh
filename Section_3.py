#Q6
cities = ["Bhopal", "Indore", "Delhi", "Mumbai", "Pune", "Nagpur", "Raipur", "Jaipur"]
print(cities[:4])
print(cities[4:])

cities.append("Kolkata")
cities.pop(0)

city_tuple = tuple(cities)
print(city_tuple)



#Q7
students = {"Kashish", "Archana", "Deepak", "Ashish", "Rahul", "Archana"}
print(students)

students.add("Suresh")
students.add("Ramesh")
print(students)

marks = {"Kashish" : 85, "Archana" : 90, "Deepak" : 70, "Ashish" : 29, "Rahul" : 88}

for name, score in marks.items():
    if score >= 75:
        print(name, "Distinction")
        
    elif score >= 60:
        print(name, "Pass")
        
    else:
        print(name, "Fail")