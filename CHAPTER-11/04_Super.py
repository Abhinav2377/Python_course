class Employee:
    def __init__(self):
        print("Constructor of Employee")
    a = 10

class Programmer(Employee):
    def __init__(self):
        print("Constructor of Programmer")
    b = 7

class Manager(Programmer):
    def __init__(self):
        super().__init__() # super this will also run parent constructor: Programmer
        print("Constructor of Manager")
    c = 11

# o = Employee()
# print(o.a)# prints  the a attributes


# # o = Programmer()
# # print(o.a,o.b)

b = Manager()
print(b.a,b.b,b.c)