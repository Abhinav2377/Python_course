class Employee:
    a = 10

class Programmer(Employee):
    b = 7

class Manager(Programmer):
    c = 11

o = Employee()
print(o.a)# prints  the a attributes
# print(o.b)# shows an error as there is no b attribute in employee class

o = Programmer()
print(o.a,o.b)

b = Manager()
print(b.a,b.b,b.c)