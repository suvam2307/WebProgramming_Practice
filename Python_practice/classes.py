#classs are the Bluprint for creating objects. It is a way to bundle data and functionality together. Creating a new class creates a new type of object, allowing new instances of that type to be made. Each class instance can have attributes attached to it for maintaining its state. Class instances can also have methods (defined by its class) for modifying its state.
class Flight:
    def __init__(self,capacity):
        self.capacity = capacity
        self.passengers = []

    def add_passenger(self,name):
        if not self.open_seats():
            return False
        self.passengers.append(name)
        return True

    def open_seats(self):
        return self.capacity - len(self.passengers)

f1=Flight(5)

people=["Alice","Bob","Charlie","David","Eve","Frank"]

for p in people:
    sucess = f1.add_passenger(p)
    if sucess:
        print(f"Added {p} to flight successfully.")
    else:
        print(f"No available seats for {p}.")
    