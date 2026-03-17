class Car:
    """
    Task 1
    - Define a class named Car with attributes: make, model, year
    - Initialize these attributes in the __init__ method
    - Add a method named describe_car() that prints "Year Make Model"
    """

    # Constructor method to initialize attributes
    def __init__(self, make, model, year):
        self.make = make    # Car brand (e.g., Toyota)
        self.model = model  # Car model (e.g., Corolla)
        self.year = year    # Manufacturing year (e.g., 2020)

    # Method to describe the car
    def describe_car(self):
        print(f"{self.year} {self.make} {self.model}")


# Task 2: Create an instance and call the method

# Creating a Car object
car1 = Car("Toyota", "Corolla", 2020)

# Calling the method
car1.describe_car()  # Expected output: 2020 Toyota Corolla