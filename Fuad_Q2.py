#Задание N1

class SheepHerder:
    def __init__(self):
        self.sheep_count = 30

    def shear_sheep(self):
        print("Shearing", self.sheep_count, "sheep")

class CowHerder:
    def __init__(self):
        self.cow_count = 15

    def milk_cows(self):
        print("Milking", self.cow_count, "cows")

class UniversalHerder(SheepHerder, CowHerder):
    def __init__(self):
        SheepHerder.__init__(self)
        CowHerder.__init__(self)

Farmer = UniversalHerder()
Farmer.shear_sheep()
Farmer.milk_cows()