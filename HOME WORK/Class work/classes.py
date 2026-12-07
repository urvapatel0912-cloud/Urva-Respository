class Car:
    def __init__(self, registration_number, maximum_speed):
        self.registration_number = registration_number
        self.maximum_speed = maximum_speed
        self.current_speed = 0
        self.travelled_distance = 0

    def accelerate(self, change_of_speed):
        new_speed = self.current_speed + change_of_speed

        if new_speed > self.maximum_speed:
            new_speed = self.maximum_speed
        elif new_speed < 0:
            new_speed = 0

        self.current_speed = new_speed

    def drive(self, hours):
        self.travelled_distance += self.current_speed * hours


# ---------- Main program ----------

# Assignment 01: create the car and print its properties
car = Car("ABC-123", 142)

print("--- Initial properties ---")
print(f"Registration number: {car.registration_number}")
print(f"Maximum speed: {car.maximum_speed} km/h")
print(f"Current speed: {car.current_speed} km/h")
print(f"Travelled distance: {car.travelled_distance} km")

# Assignment 02: accelerate and emergency brake
car.accelerate(30)
car.accelerate(70)
car.accelerate(50)
print("\n--- After accelerating ---")
print(f"Current speed: {car.current_speed} km/h")

car.accelerate(-200)
print("\n--- After emergency brake ---")
print(f"Final speed: {car.current_speed} km/h")

# Assignment 03: drive (example from the assignment)
car.travelled_distance = 2000
car.accelerate(60)
car.drive(1.5)
print("\n--- After driving ---")
print(f"Current speed: {car.current_speed} km/h")
print(f"Travelled distance: {car.travelled_distance} km")