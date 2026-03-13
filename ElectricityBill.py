usage = float(input("Enter electricity usage (kwh): "))

if usage <= 100:
    price = 0.10
elif usage <= 300:
    price = 0.15
else:
    price = 0.20

total_bill = usage * price 
print("Total electricity bill: $", total_bill)
