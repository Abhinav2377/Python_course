# Create a class “Programmer” for storing information of few programmers working a
# Microsoft

class Programmer:
    company = "Microsoft"

    def __init__(self,name,salary,pin):
        self.name = name
        self.salary = salary
        self.pin = pin

p = Programmer("Abhinav",160000,413115)

print(p.name,p.salary,p.pin,p.company)