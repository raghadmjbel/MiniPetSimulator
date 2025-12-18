class Pet:
    def __init__(self, name, energy_level):
        self.name = name
        self.energy_level = energy_level

    def feed_pet(self):
        self.energy_level += 5
        print("Pet has been fed. Energy increased!")


