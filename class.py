# Polymorphism Challenge: Vehicles with move()
class Car:
	def move(self):
		print("Driving 🚗")

class Plane:
	def move(self):
		print("Flying ✈️")

# Example usage
if __name__ == "__main__":
	vehicles = [Car(), Plane()]
	for v in vehicles:
		v.move()
# Smartphone class
class Smartphone:
	def __init__(self, brand, model, storage, battery_life):
		self.brand = brand
		self.model = model
		self.storage = storage  # in GB
		self.battery_life = battery_life  # in hours

	def call(self, number):
		return f"Calling {number} from {self.brand} {self.model}..."

	def charge(self):
		return f"Charging {self.brand} {self.model}."

	def get_specs(self):
		return f"Brand: {self.brand}, Model: {self.model}, Storage: {self.storage}GB, Battery: {self.battery_life}h"

# Inheritance: GamingSmartphone extends Smartphone
class GamingSmartphone(Smartphone):
	def __init__(self, brand, model, storage, battery_life, gpu):
		super().__init__(brand, model, storage, battery_life)
		self.gpu = gpu

	def play_game(self, game):
		return f"Playing {game} on {self.brand} {self.model} with {self.gpu} GPU!"

	# Polymorphism: override get_specs
	def get_specs(self):
		base_specs = super().get_specs()
		return f"{base_specs}, GPU: {self.gpu}"
