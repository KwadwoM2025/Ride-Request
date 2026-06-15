#Create a ride request for a ride-sharing application. 
# The request should include the following details: pickup location, drop-off location, requested time, and any special instructions for the driver. 

import random
import time



class Driver:
    def __init__(self, name, vehicle, location):
        self.name = name
        self.vehicle = vehicle
        self.location = location
        self.is_available = True

    def __str__(self):
        instance ="Available" if self.is_available else "Not Available"
        return f"Driver: {self.name}, Vehicle: {self.vehicle}, Location: {self.location}, Status: {instance}"
    
class RideSystem:
    def __init__(self):
        self.drivers = []
        self.rides = []
    def add_driver(self):
        name = input("Enter driver's name: ")
        vehicle = input("Enter driver's vehicle: ")
        location = input("Enter driver's location: ")
        driver = Driver(name, vehicle, location)
        self.drivers.append(driver)
        print("Details added successfully!\n")

    def view_available_drivers(self):
        if not self.drivers:
            print("No drivers available.")
            return
        print("Available Drivers:")
        for driver in self.drivers:
            if driver.is_available:
                print(driver)

    def request_ride(self):
        if not self.drivers:
            print("No drivers available to request a ride.")
            return
        pickup_location = input("Enter pickup location: ")
        dropoff_location = input("Enter your destination:  ")

        requested_time = input("Enter requested time (e.g., '2024-06-15 14:30'): ")
        special_instructions = input("Enter any special instructions for the driver: ")

        print("\nRequesting a ride...")
        time.sleep(3)  # Simulate delay
        print(f"Ride requested from {pickup_location} to {dropoff_location} at {requested_time}.")

        distance = random.randint(1, 20)  # Simulate distance in kilometers

        while distance > 0:
            print(f"Distance away: {distance} km")
            print(f"Estimated time to arrival: {distance * 2} minutes")  # Assuming 2 minutes per km
            time.sleep(2)  # Simulate delay
            distance -= 1

        print("Your driver has arrived at the pickup location.")
        print("Please follow the instructions provided to the driver for a smooth ride experience.")
        print(f"Special Instructions: {special_instructions}")
        print("The ride is now in progress. Enjoy your ride!")

        trip_distance = random.randint(1, 20)  # Simulate trip distance in kilometers

        base_fare = 5.0  # Base fare in Ghana cedis
        cost_per_km = 2.0  # Cost per kilometer in Ghana cedis
        total_cost = base_fare + (cost_per_km * trip_distance)
        print(f"Total cost of the ride: {total_cost} GHS")

        print("You will be charged upon completion of the ride. Please ensure you have sufficient funds in your account.")

        while trip_distance > 0:
            print(f"Distance to destination: {trip_distance} km")
            print(f"Estimated time to destination: {trip_distance * 2} minutes")  # Assuming 2 minutes per km
            time.sleep(2)  # Simulate delay
            trip_distance -= 1

        print(f"The total cost of the ride is: {total_cost} GHS")
        time.sleep(10)  # Simulate delay for payment processing
        print("You have arrived at your destination. Thank you for riding with us!")

        available_drivers = list(filter(lambda d: d.is_available, self.drivers))
        if not available_drivers:
            print("No drivers are currently available for your ride request.")
            return
        print("\nAvailable Drivers:")
        for driver in available_drivers:
            print(driver)

    def run(self):
        while True:
            print("\n Welcome to KM's Ride-Sharing Application")
            print("1. Add Driver")
            print("2. View Available Drivers")
            print("3. Request a Ride")
            print("4. Exit")

            choice = input("Enter your choice (1-4): ")

            if choice == '1':
                self.add_driver()
            elif choice == '2':
                self.view_available_drivers()
            elif choice == '3':
                self.request_ride()
            elif choice == '4':
                print("Exiting the application.")
                break
            else:
                print("Invalid choice. Please try again.")

if __name__ == '__main__':
    ride_system = RideSystem()
    ride_system.run()

        





    




        