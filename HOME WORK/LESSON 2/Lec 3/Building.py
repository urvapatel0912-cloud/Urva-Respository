from Elevator import Elevator

class Building:
    def __init__(self, bottom_floor, top_floor, elevator_count):
        self.bottom_floor = bottom_floor
        self.top_floor = top_floor
        self.elevators = []

        for i in range(elevator_count):
            self.elevators.append(Elevator(bottom_floor, top_floor))


    def run_elevator(self, elevator_number, destination_floor):

        if elevator_number < 1 or elevator_number > len(self.elevators):
            print("That elevator does not exist.")
            return
        print(f"Running elevator {elevator_number} to floor {destination_floor}:")
        self.elevators[elevator_number - 1].go_to_floor(destination_floor)

    def fire_alarm(self):
        print("FIRE ALARM! Moving all elevators to the bottom floor.")
        # go through every elevator and send it to the bottom floor
        for number, elevator in enumerate(self.elevators, start=1):
            print(f"Elevator {number}:")
            elevator.go_to_floor(self.bottom_floor)

            def fire_alarm(self):
                print("FIRE ALARM! Moving all elevators to the bottom floor.")

            # go through every elevator and send it to the bottom floor
            for number, elevator in enumerate(self.elevators, start=1):
                print(f"Elevator {number}:")
                elevator.go_to_floor(self.bottom_floor)