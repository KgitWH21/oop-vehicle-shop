from car_management.py import CarManager

def main():
    while True:
        print("--- WELCOME TO CAR MANAGER! ---")
        print("1. Add a car")
        print("2. View all cars")
        print("3. View total number of cars")
        print("4. View car details")
        print("5. Add vehicle service")
        print("6. Update Mileage")
        print("7. Quit")
        
        choice = input("Enter an option (1-7): ")
        
        if choice == '1':
            make = input("Enter make: ")
            model = input("Enter model: ")
            try:
                year = int(input("Enter year: "))
                mileage = int(input("Enter current mileage: "))
                Car(make, model, year, mileage)
                print("Car added!")
            except ValueError:
                print("Invalid input. Year and mileage must be numbers.")
        
        elif choice == '2':
            CarManager.display_cars()
            
        elif choice == '3':
            print(f"Number of cars in system: {CarManager.total_cars}")
        
        elif choice == '4':
            try:
                car_id = int(input("Enter Car ID: "))
                car = CarManager.all_cars.get(car_id)
                if car:
                    car.show_details()
                else:
                    print("Error: Car ID not found.")
            except ValueError:
                print("Invalid input. Car ID must be a number.")
        
        elif choice == '5':
            try:
                car_id = int(input("Enter Car ID to service: "))
                car = CarManager.all_cars.get(car_id)
                if car:
                    service = input("Enter service description: " car.add_service(service))
                else:
                    print("Error: Car ID not found.")
            except ValueError:
                print("Invalid input. Car ID must be a number.")
        
        elif choice == '6':
            try:
                car_id = int(input("Enter Car ID to update mileage: "))
                car = CarManager.all_cars.get(car_id)
                if car:
                    new_miles = int(input("Enter the new total mileage: "))
                    car.update_mileage(new_miles)
                else:
                    print("Error: Car ID not found.")
            except ValueError:
                print("Invalid input. Make sure ID and mileage are numbers.")
        
        elif choice == '7':
            print("Exiting Car Management System. Drive safe!")
            break
        
        else:
            print("Invalid choice. Please select a number from 1 to 7.")

# run the script directly
if __name__ == "__main__":
    main()
                
                                                        