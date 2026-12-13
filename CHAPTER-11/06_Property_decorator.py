class Employee:
    a = 1
    
    @classmethod #when we use this it will show class method
    def show(cls):
        print(f"The class attribute of a is {cls.a}")

    @property
    def name(self):
        return f"{self.fname} {self.lname}"

    @name.setter
    def name(self,value):
        self.fname = value.split(" ")[0]        
        self.lname = value.split(" ")[1]        
       


e = Employee()
e.a = 10

e.name = "Abhinav Khomane"
print(e.fname, e.lname)
e.show()        