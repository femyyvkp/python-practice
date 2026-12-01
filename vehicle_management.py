class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def show_details(self):
        print("Brand:", self.brand)
        print("Speed:", self.speed, "km/h")

    def start(self):
        print("Vehicle is starting...")


class Car(Vehicle):
    def __init__(self, brand, speed, fuel):
        super().__init__(brand, speed)
        self.fuel = fuel

    def start(self):
        print("Car engine started!")

    def show_details(self):
        super().show_details()
        print("Fuel:", self.fuel)


class Bike(Vehicle):
    def __init__(self, brand, speed, type):
        super().__init__(brand, speed)
        self.type = type

    def start(self):
        print("Bike engine started!")

    def show_details(self):
        super().show_details()
        print("Bike type:", self.type)


vehicles = []

while True:
    print("\n===== VEHICLE MANAGEMENT =====")
    print("1. Add Car")
    print("2. Add Bike")
    print("3. Show Vehicles")
    print("4. Start All Vehicles")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        brand = input("Enter car brand: ")
        speed = int(input("Enter speed: "))
        fuel = input("Enter fuel type: ")

        vehicles.append(Car(brand, speed, fuel))
        print("Car added!")

    elif choice == "2":
        brand = input("Enter bike brand: ")
        speed = int(input("Enter speed: "))
        bike_type = input("Enter bike type: ")

        vehicles.append(Bike(brand, speed, bike_type))
        print("Bike added!")

    elif choice == "3":
        if not vehicles:
            print("No vehicles available.")
        else:
            for vehicle in vehicles:
                print("\n----------------")
                vehicle.show_details()

    elif choice == "4":
        if not vehicles:
            print("No vehicles available.")
        else:
            for vehicle in vehicles:
                vehicle.start()

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")