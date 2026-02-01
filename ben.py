# Lets do python

print("Hello World, This is Python learning")

name = input("What is your name? ")

if name == "Ben":
    evil_status = input("Are you evil?\n")
    if evil_status == "yes!":
        print("You are not welcomed here! Get out of here")
        exit()
    else:
        print("So you are one of those good Bens.")
else:
    print("Hello " + name + ", thank you so much for coming today.\n\n\n")
