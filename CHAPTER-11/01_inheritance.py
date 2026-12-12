class Employee:
    company = "TCS"
    def show(self):
        print(f"The name of the Employee is {self.name} and the salary  is {self.salary}")


class Programmer(Employee):
    company = "Microsoft"
    def showLanguage(Self):
        print(f"The name is {self.name} and he is good with {self.language}language")

a = Employee()
b = Programmer()

print(a.company,b.company)
