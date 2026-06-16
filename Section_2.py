#Q4
class InvalidAgeError(Exception):
    pass

class InvalidMarkError(Exception):
    pass

try:
    name = input("Name: ")
    age = int(input("Age: "))
    marks = int(input("Marks: "))
    
    if age < 15 or age > 30:
        raise InvalidAgeError("Invalid age")
    
    if marks < 0 or marks > 100:
        raise InvalidMarkError("Invalid marks")
    
    print("Student registered successfully")
        
except InvalidAgeError as e:
    print(e)
    
except InvalidMarkError as e:
    print(e)
    
finally:
    print("Registration process completed")
    
    
#Q5
try:
    file = input("Enter file name: ")
    
    with open(file, "r") as f:
        lines = f.readlines()
        
        if len(lines) == 0:
            print("File is empty")
        else:
            print("Total Lines:", len(lines))
            
except FileNotFoundError:
    print("File does not exist")
    
finally:
    print("Operation complete")