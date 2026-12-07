class Vehicle:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def info(self):
        print (f"Brand:{self.brand} \nColor:{self.color}")


class Scooter(Vehicle):
    def __init__(self, brand, color):
        super().__init__(brand, color)


class Car(Vehicle):
    def __init__(self, brand, color):
        super().__init__(brand, color)


class Bus(Vehicle):
    def __init__(self, brand, color):
        super().__init__(brand, color)


s = Scooter("Honda", "Red")
c = Car("Toyota", "Black")
b = Bus("Volvo", "White")

print("Scooter:")
s.info()


print("Car:")
c.info()

print("Bus:")
b.info()