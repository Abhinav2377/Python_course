# Create a class ‘Petsʼ from a class ‘Animalsʼ and further create a class ‘Dogʼ from ‘Petsʼ.
# Add a method ‘barkʼ to class ‘Dogʼ

class Animal:
    pass

class Pets:
    pass

class Dog(Pets):
    @staticmethod #we dont want self in bark
    def bark():
        print("Bow Bow Bow")
    

d = Dog
d.bark()    
    

