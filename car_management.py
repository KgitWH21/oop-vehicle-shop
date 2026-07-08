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
    
    # -- Class  
    @classmethod
    def display_cars(cls):
        # make a summary of all cars
        if cls.all_cars == {}:
            print("There are no cars in the system.")
            return
        print("--All Cars--")
        for car_id, car in cls.all_cars.items():
            print(f"ID {car_id}: {car._year} {car._make} {car._model}")
            
print("---- WELCOME ----")
print
