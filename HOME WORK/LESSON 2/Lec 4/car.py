class Car:
    def __init__(self, registration_number, maximum_speed):
        self.registration_number = registration_number
        self.maximum_speed = maximum_speed
        self.current_speed = 0
        self.travelled_distance = 0

    def accelerate(self, change_of_speed):
        self.current_speed += change_of_speed


        if self.current_speed > self.maximum_speed:
            self.current_speed = self.maximum_speed
        elif self.current_speed < 0:
            self.current_speed = 0

    def drive(self, hours):
        self.travelled_distance += self.current_speed * hours


# ---------- Main program ----------

# Part 1: create the car and print its properties
car = Car("ABC-123", 142)
print("Registration number:", car.registration_number)
print("Maximum speed:", car.maximum_speed, "km/h")
print("Current speed:", car.current_speed, "km/h")
print("Travelled distance:", car.travelled_distance, "km")

# Part 2: accelerate
car.accelerate(30)
car.accelerate(70)
car.accelerate(50)
print("Current speed:", car.current_speed, "km/h")   # 142 (capped)

car.accelerate(-200)  # emergency brake
print("Final speed:", car.current_speed, "km/h")      # 0 (floored)

# Part 3: drive example from the task
car.travelled_distance = 2000
car.current_speed = 60
car.drive(1.5)
print("Travelled distance:", car.travelled_distance, "km")  # 2090.0