salary = float(input("Enter employee salary: "))
years = int(input("Enter years of service: "))

if years >= 10:
    bonus = salary * 0.25
elif years >= 5:
    bonus = salary * 0.15
elif years >= 1:
    bonus = salary * 0.05
else:
    bonus = 0

print("Bonus:", bonus)