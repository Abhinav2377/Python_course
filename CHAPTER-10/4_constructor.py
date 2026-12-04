class Employee:
    language = "Python"
    salary = 120000

    def __init__(self,name,salary,language): # dunder method which is automatically called
        self.name = name
        self.salary = salary
        self.language = language
        print("I am creating an object")


    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary} ")

    @staticmethod
    def greet():
        print("Good morning")    

harry = Employee("Pranav",1300000,"Javascript")
# harry.name = "Abhinav"
print(harry.name,harry.salary)