class Car:
    total_cars = 0

    def __init__(self, year):
        self.year = year
        Car.total_cars += 1

    def car_age(self):
        return 2026 - self.year

car1 = Car(2020)
car2 = Car(2018)
car3 = Car(2021)

print("Car 1 age:", car1.car_age(), "years")
print("Car 2 age:", car2.car_age(), "years")
print("Car 3 age:", car3.car_age(), "years")
print("Total cars:", Car.total_cars)