#Задание N2

class Chef:
    def __init__(self, cook, other_food, drink, price):
        self.cook = cook
        self.other_food = other_food
        self.price = price
        self.drink = drink
        self.pizzaria_brand = "Pizza_Hut"


class Client:
    def __init__(self):
        self.pizza = 0
        self.other_foods = 0
        self.money = 50
        self.total_price = 0

    def chose(self):
        self.pizza = "Pepperoni_and_Mushroom"
        self.other_foods = "French Fries"
        self.drink = "Pepsi"

    def price(self):
        pizza_price = 12
        fries_price = 5
        pepsi_price = 1
        self.total_price = pizza_price + fries_price + pepsi_price

    def paid(self, chef):
        self.money = self.money - chef.price
        print("Chef from", chef.pizzaria_brand, "cooked", chef.cook, "and", chef.other_food, "and gave cold", chef.drink)
        print("Order paid! Money left:", self.money)



povar = Chef("Pepperoni_and_Mushroom", "French Fries", "Pepsi",12)
klient = Client()


klient.chose()
klient.price()
klient.paid(povar)




