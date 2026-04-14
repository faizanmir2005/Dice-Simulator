import random
while True:
    dice=random.randint(1,6)
    print("Dice number:",dice)

    user=input("do you want roll again (yes/no):").lower()
    if user == "yes":
        continue
    elif user == "no" :
        print("thank you")
        break
    else:
        print("invalid input")
        break
        