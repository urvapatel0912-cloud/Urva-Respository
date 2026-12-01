class Car:
    def __init__(self, travelled_distance=0, current_speed=0):
        self.travelled_distance = travelled_distance
        self.current_speed = current_speed

    def drive(self, hours):
        self.travelled_distance += self.current_speed * hours

car = Car(travelled_distance=2000, current_speed=60)
car.drive(1.5)
print(car.travelled_distance)  # 2090.0