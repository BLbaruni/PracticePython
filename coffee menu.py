name = input("What is your Name? ")

print("Hello " + name + ",Thank you so much for coming today.\n\n\n")

menu = ("Black coffee ,Expresso , Latte , Cappucino, Frappocino")

order = input( name +"What would you like from our menu today ? here is what we are serving today" + menu)

quantity = input("How many coffees would you like ? \n")


if order== "Frappocino":
    price = 13
elif order == "Black coffee":
    price = 3
elif  order== "Expresso":
    price = 5
elif order == "Latte":
    price = 7
elif order == "Cappucino":
    price = 9
else:
    print("Sorry we do not serve that here. ")
    price = 0


print(price)