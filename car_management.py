class CarManager:
    # dictionary to store all car instances
    all_cars = {}
    # int to track all cars
    total_cars = 0
    
    def __init__(self, make:str, model:str, year:int, mileage:int):
        CarManager.total_cars += 1
        
        self._id = CarManager.total_cars
        self._make = make
        self._model = model
        self._year = year
        self._mileage = mileage
        self._services = []
        
        #update instance to dictionary
        CarManager.all_cars[self._id] = self
    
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
    
    # create instance methods
    def show_details(self):
        # display details for a specific car
        print(f"--Car {self._id} details--")
        print(f"Make: {self._make}")
        print(f"Model: {self._model}")
        print(f"Year: {self._mileage:,} miles")
        
        if self._services:
            print("Services: " + ", ".join(self._services))
        else:
            print("No service recorded.")
    
    def add_service(self, service_name:str):
        #Adds new service to the vehicle record
        self._services.append(service_name)
        print(f"Success: '{service_name}' added to car ID {self._id}.")
    
    def update_mileage(self, new_mileage:int):
        if new_mileage >= self._mileage:
            self._mileage = new_mileage
            print(f"Good to go: Mileage updated to {self._mileage:,} miles.")
        else:
            print("Error. New mileage can't be lower than current mileage.")


    
            

