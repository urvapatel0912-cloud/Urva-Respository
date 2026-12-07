from Elevator import Elevator
from Building import Building


h = Elevator(0, 10)
h.go_to_floor(int(input("Enter floor you want to go (0-10 floors):"))) # go to a floor of your choice
print(f"Right now elevator is on {h.current_floor} floor \n{"-+-" * 14}")
print("-+--*-" * 7)

print(f"Elevator is going back to ground floor 0")

h.go_to_floor(h.bottom_floor)
print("\n")

print("===== Building Elevator System =====\n")

b = Building(1, 5,3)

b.run_elevator(1, 5)
print("-" * 30)

b.run_elevator(2, 3)
print("-" * 30)

b.run_elevator(3, 2)
print("-" * 30)

b.fire_alarm()
