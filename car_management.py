class CarManager:
    # dictionary to store all car instances
    all_cars = {}
    # int to track all cars
    total_cars = 0
    
    def __init__(self, make, model, year, mileage):
        Car.total_cars += 1
        
        self._id = Car.total_cars
        self._make = make
        self._model = model
        self._year = year
        self._mileage = mileage
        self._services = []
        
        #update instance to dictionary
        Car.all_cars[self._id] = self
    
    def add_car()

print("---- WELCOME ----")
print
