class Car:

  def __init__(self, make, model, year, color):
    self.make = make
    self.model = model
    self.year = year
    self.color = color

car1 = Car("Toyota", "Corolla", 2020, "Red")
print(car1.make)
print(car1.model)
print(car1.year)
print(car1.color)
