class Attendee:
    def __init__(self, name, attendee_id):
        self.name = name
        self.attendee_id = attendee_id

    def info(self):
        return f"{self.name} (ID: {self.attendee_id})"


class Session:
    def __init__(self, session_title, max_capacity):
        self.session_title = session_title
        self.max_capacity = max_capacity
        self.registered_attendees = []

    def add_attendee(self, attendee):
        if len(self.registered_attendees) < self.max_capacity:
            self.registered_attendees.append(attendee)
            print(f"{attendee.name} was added to {self.session_title}.")
        else:
            print(f"Session is full. {attendee.name} could not be added.")

    def remove_attendee(self, attendee):
        if attendee in self.registered_attendees:
            self.registered_attendees.remove(attendee)
            print(f"{attendee.name} was removed.")
        else:
            print(f"{attendee.name} is not registered.")

    def list_attendees(self):
        print(f"Attendees in {self.session_title}:")
        for attendee in self.registered_attendees:
            print(attendee.info())

a1 = Attendee("Urva", "A001")
a2 = Attendee("Partik", "A002")
a3 = Attendee("Reshav", "A003")

python_session = Session("Python Basics", 2)
python_session.add_attendee(a1)
python_session.add_attendee(a2)
python_session.add_attendee(a3)
python_session.list_attendees()
python_session.remove_attendee(a1)
python_session.add_attendee(a3)      #
python_session.list_attendees()