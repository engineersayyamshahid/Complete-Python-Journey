def get_event_date(event):
    return event.date


#  This function finds who is currently logged in on every machine.
def current_users(events):
    events.sort(key=get_event_date)

    machines = {}

    for event in events:
        if event.machine not in machines:
            machines[event.machine] = set()

        if event.type == "login":
            machines[event.machine].add(event.user)

        elif event.type == "logout":
            machines[event.machine].remove(event.user)

    return machines


def generate_report(machines):
    for machine, users in machines.items():
        if len(users) > 0:
            user_list = ", ".join(users)
            print("{}: {}".format(machine, user_list))
            
            
            
class Event:
    def __init__(self, date, user, machine, type):
        self.date = date
        self.user = user
        self.machine = machine
        self.type = type


events = [
    Event(1, "Ali", "Server1", "login"),
    Event(2, "Sara", "Server1", "login"),
    Event(3, "Ali", "Server1", "logout"),
    Event(4, "Ahmed", "Server2", "login"),
]

machines = current_users(events)
generate_report(machines)

