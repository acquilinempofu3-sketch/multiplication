class Car:
    def __init__(self, brand, fuel):
        self.brand = brand
        self.fuel = fuel

    def drive(self):
        try:
            if self.fuel <= 0:
                raise ValueError("Not enough fuel to drive")

            print(self.brand + " driving")

        except ValueError as e:
            print("Error:", e)

car = Car("Toyota", 5)
car.drive()
