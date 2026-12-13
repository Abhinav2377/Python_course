class Employee:
    company = "TCS"
    name = "Abhinav"
    def show(self):
        print(f"The name of the Employee is {self.name} and the company  is {self.company}")


class coder:
    language = "Python"
    def printLanguage(self):
        print(f"out of all language here is your language: {self.language}")

class Programmer(Employee,coder):
    company = "Microsoft"
    def showLanguage(self):
        print(f"The name is {self.company} and he is good with {self.language} language")

a = Employee()
b = Programmer()

b.show()
b.printLanguage()
b.showLanguage()
