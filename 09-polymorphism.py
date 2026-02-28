# Polymorphism - ability of an object to have many forms 

# example of a class without polymorphism
class Car:
    def __init__(self, brand, model, year, number_of_doors):
        self.brand = brand
        self.model = model
        self.year = year
        self.number_of_doors = number_of_doors
        
    def start_car(self):
        print("Car is starting.")
    
    def stop_car(self):
        print("Car is stopping.")
        
class Motorcycle:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        
    def start_motorcycle(self):
        print("Motorcycle is starting.")
        
    def stop_motorcycle(self):
        print("Motorcyle is stopping.")
        
vehicles = [
    Car('Ford', 'Fairlane', '1967', 4),
    Motorcycle('Aprilia', 'RSV4', '2012')
]

# we have to use if/else conditionals to loop through the list since the list contains objects of different classes with different methods in a long ugly code 

for vehicle in vehicles:
    if isinstance(vehicle, Car):
        print(f'Inspecting {vehicle.brand} {vehicle.model} ({type(vehicle).__name__})')
        vehicle.start_car()
        vehicle.stop_car()
        
    elif isinstance(vehicle, Motorcycle):
        print(f'Inspecting {vehicle.brand} {vehicle.model} ({type(vehicle).__name__})')
        vehicle.start_motorcycle()
        vehicle.stop_motorcycle()
        
    else:
        raise Exception('Object is not a valid vehicle')
    
# this issue can be solve with polymorphism
