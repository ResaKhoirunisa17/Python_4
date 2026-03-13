vechile = input("Enter vechile type (motorcycle/car/bus): ")
hours = int(input("Enter parking hours: "))

if vechile == "motorcycle":
    first = 1
    extra = 0.5
elif vechile == "car":
    first = 2
    extra = 1
elif vechile == "bus":
    first = 3
    extra = 2
else: 
    print("Invalid vechile type")
    exit()

if hours <= 1:
    fee = first
else:
    fee = first + (hours - 1) * extra

print("Parking fee: $", fee)