class Dog:
    # Class variable
    species = "Canine"

    def __init__(self, name, breed):
        # Two instance variables
        self.name = name
        self.breed = breed

    def display_details(self):
        print(f"Dog Name: {self.name}")
        print(f"Breed: {self.breed}")
        print(f"Species: {Dog.species}")
        print("-" * 25)


# Creating 5 dog instances with different breeds
dogs = [
    Dog("Max", "German Shepherd"),
    Dog("Bella", "Golden Retriever"),
    Dog("Charlie", "Beagle"),
    Dog("Luna", "Poodle"),
    Dog("Rocky", "Boxer"),
]

# Display details for all 5 dogs
print("--- Dog Details ---")
for dog in dogs:
    dog.display_details()
