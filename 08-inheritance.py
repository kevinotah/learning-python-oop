# Inheritance - creating new classes based on already existing classes. The new classes are called subclasses and the already existing ones are callled superclasses

# examples: A Car (subclass) is a Vehicle (superclass)
# A Bike (subclass) is a Vehicle (superclass)

class Vehicle: # superclass
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        
    def start(self):
        print("Vehicle is starting")
        
    def stop(self):
        print("Vehicle is stopping")
        
class Car(Vehicle): # subclass
    def __init__(self, brand, model, year, number_of_doors, number_of_wheels):
        super().__init__(brand, model, year)
        # super() helps us access the methods and attributes of the superclass
        self.number_of_doors = number_of_doors
        self.number_of_wheels = number_of_wheels
        
class Bike(Vehicle): # subclass
    def __init__(self, brand, model, year, number_of_wheels):
        super().__init__(brand, model, year)
        self.number_of_wheels = number_of_wheels
        
car1 = Car('Ford', 'Fairlane', '1967', 2, 4)
bike1 = Bike('Aprilia', 'RSV4', '2012', 2)

print(car1.__dict__)
print(bike1.__dict__)

car1.start()
bike1.start()
# they both print the same message since they inherit the method from the same class
