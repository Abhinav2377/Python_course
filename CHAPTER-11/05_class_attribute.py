class Employee:
    a = 1
    @classmethod #when we use this it will show class method
    def show(cls):
        print(f"The class attribute of a is {cls.a}")
       

e = Employee()
e.a = 10
e.show()        