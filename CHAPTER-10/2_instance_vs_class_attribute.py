class Employee: #class 
    language = "Python"# This is class attribute
    salary = 1200000

harry = Employee() #harry is object
harry.language = "java"# This is an instance attribute
print(harry.language,harry.salary)


#insatnce attributes take prefernces over class attributes during assignment and retrieval
# java will print not python