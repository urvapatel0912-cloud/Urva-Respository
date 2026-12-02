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

car = Car("ABC-123", 390)

car.accelerate(30)
print(f"Current speed for {car.registration_number}: {car.current_speed} km/h")
car.accelerate(70)
print(f"Current speed for {car.registration_number}:  {car.current_speed} km/h")
car.accelerate(50)
print(f"Current speed for {car.registration_number}:  {car.current_speed} km/h")

car.accelerate(-60)
print(f"Final speed for {car.registration_number}: {car.current_speed} km/h")