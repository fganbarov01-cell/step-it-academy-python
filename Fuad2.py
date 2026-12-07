import random

class Cat:
    def __init__(self, name, fur_color, age=0,):
        self.name = name
        self.age = age
        self.fur_color = fur_color
        self.hunger = 30
        self.health = 100
        self.agility = 10
        self.thirst = 20
        self.alive = True

    def to_eat(self):
        print("Кушает кошачий корм!")
        self.health += 5
        self.hunger -= 25

        if self.hunger <= 0:
            self.hunger = 0

    def to_drink(self):
        print("Кошка пьёт!")
        self.thirst -= 30
        self.health += 3
        if self.thirst < 0:
            self.thirst = 0

    def to_sleep(self):
        print("Кошка спит!")
        self.health += 10
        self.hunger += 10

    def to_play(self):
        print("Кошка играет!")
        self.agility += 5
        self.hunger += 15
        self.health -= 5

    def end_of_day(self):
        print("Health =", self.health)
        print("Hunger =", self.hunger)
        print("Thirst =", self.thirst)
        print("Agility =", self.agility)


    def live(self, day):
        print("Day", day, "of", self.name)

        if self.hunger >= 70:
            self.to_eat()
        elif self.thirst >= 70:
            self.to_drink()
        elif self.health <= 30:
            self.to_sleep()
        else:
            action = random.choice([self.to_eat, self.to_drink, self.to_sleep, self.to_play])
            action()

        self.end_of_day()
        self.is_alive()

    def is_alive(self):
        if self.hunger >= 100:
            print("Too hungry...")
            self.alive = False
        elif self.thirst >= 100:
            print("Too thirsty...")
            self.alive = False
        elif self.health <= 0:
            print("No health...")
            self.alive = False

my_cat = Cat(name="Barsik", fur_color="ginger", age=1)

for day in range(1, 7):
    if my_cat.alive == False:
        break
    my_cat.live(day)








