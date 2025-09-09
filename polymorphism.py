class Vehicle:
    def move(self):
        # Base method (can be overridden by subclasses)
        print("The vehicle is moving...")

# Subclasses with polymorphic behavior
class Car(Vehicle):
    def move(self):
        print("🚗 Driving on the road...")

class Plane(Vehicle):
    def move(self):
        print("✈️ Flying in the sky...")

class Bicycle(Vehicle):
    def move(self):
        print("🚲 Pedaling on the street...")

class Boat(Vehicle):
    def move(self):
        print("⛵ Sailing on the water...")


# Create a list of different vehicles
vehicles = [Car(), Plane(), Bicycle(), Boat()]

# Demonstrate polymorphism
for v in vehicles:
    v.move()  # same method name, different behavior
