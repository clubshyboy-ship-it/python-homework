def celsius_to_fahrenheitd(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit
def fahrenheit_to_celsius(fahrenheit):
    celsius = (fahrenheit - 32) * 5/9
    return celsius

number = input("Enter The Temperature: ")
boolean = input("Celsius or Fahrenheit: ")

if boolean == "Celsius":
    fahrenheit = celsius_to_fahrenheitd(number)
    print(f"{number}°C convert to Fahrenheit is: {fahrenheit:.2f}°F")
elif boolean == "Fahrenheit":
    celsius = fahrenheit_to_celsius(number)
    print(f"{number}°F convert to Celsius is: {celsius:.2f}°C")
else:
    print("Invalid Input")