
class batman:
    def __init__(self, name, superpower, secret_identity):
        self.name = name
        self.superpower = superpower
        self.secret_identity = secret_identity
    def use_power(self):
        print(f"{self.name} uses their superpower: {self.superpower}!")
    def display_info(self):
        print(f"\n--- Superhero Profile ---")
        print(f"Name: {self.name}")
        print(f"Superpower: {self.superpower}")
        print(f"Secret Identity: {self.secret_identity}")
class FlyingSuperhero(batman):

    def __init__(self, name, superpower, secret_identity, flight_speed):
        super().__init__(name, superpower, secret_identity)
        self.flight_speed = flight_speed
    def use_power(self):
        print(f"{self.name} takes to the sky, flying at {self.flight_speed} mph!")
    def report_speed(self):
        print(f"{self.name} is currently flying at {self.flight_speed} mph.")

hero1 = batman("Power puff ", "Super Strength", "John wick")
hero1.display_info()
hero1.use_power()
hero2 = FlyingSuperhero("The Soarer", "Flight", "Princess rye", 700)
hero2.display_info()
hero2.use_power() 
hero2.report_speed()