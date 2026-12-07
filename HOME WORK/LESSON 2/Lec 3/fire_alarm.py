class Elevator:
    def __init__(self, bottom_floor, top_floor):
        self.bottom_floor = bottom_floor      # lowest floor
        self.top_floor = top_floor            # highest floor
        self.current_floor = bottom_floor     # elevator starts at the bottom

    def floor_up(self):
        if self.current_floor < self.top_floor:
            self.current_floor += 1
            print(f"  Elevator is at floor {self.current_floor}")

    def floor_down(self):
        if self.current_floor > self.bottom_floor:
            self.current_floor -= 1
            print(f"  Elevator is at floor {self.current_floor}")

    def go_to_floor(self, target_floor):
        if target_floor < self.bottom_floor or target_floor > self.top_floor:
            print("  That floor does not exist.")
            return
        while self.current_floor < target_floor:
            self.floor_up()
        while self.current_floor > target_floor:
            self.floor_down()


class Building:
    def __init__(self, bottom_floor, top_floor, elevator_count):
        self.bottom_floor = bottom_floor
        self.top_floor = top_floor
        self.elevators = []                   # list of elevators in the building

        for i in range(elevator_count):
            self.elevators.append(Elevator(bottom_floor, top_floor))

    def run_elevator(self, elevator_number, destination_floor):
        if elevator_number < 1 or elevator_number > len(self.elevators):
            print("That elevator does not exist.")
            return
        print(f"Running elevator {elevator_number} to floor {destination_floor}:")
        self.elevators[elevator_number - 1].go_to_floor(destination_floor)

    def fire_alarm(self):
        print("FIRE ALARM! Moving all elevators to the bottom floor.\n")
        for number, elevator in enumerate(self.elevators, start=1):
            print(f"Elevator are going down to bottom floor :{number}:")
            elevator.go_to_floor(self.bottom_floor)

