name = input("Enter your name: ")
birth_year = float(input("Enter your birth year: "))
# age = 2026 - int(birth_year)
target = 2009
if birth_year < target:
    print(f"{name},you are very old")
else:
    print(f"{name},you are very young")