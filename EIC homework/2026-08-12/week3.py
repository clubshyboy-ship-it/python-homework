'''
Task 7
Write a program that converts distances between kilometers and miles. The user is asked to enter a distance value and its unit (kilometers or miles). The appropriate function is called based on the unit entered, and the converted distance is then printed. If the user does not enter kilometers or miles, display a message stating that this is invalid.
Enter the distance value: 100
Enter the distance unit (Kilometers or Miles): Miles
Converted distance: 160.93 kilometers
miles = kilometres / 1.60934
kilometers = miles * 1.60934
Save as miles_and_kilometres_converter.py
'''

def converter1(kilometres):
    miles = kilometres / 1.60934
    return miles
def converter2(miles):
    kilometres = miles * 1.60934
    return kilometres

distance = input("Enter the distance value")
unit = int(input("Enter the distance unit (Kilometers or Miles):"))

def converter(distance,unit):
    if unit =="Miles":
        result = converter1(distance)
        print(f"Converted distance: {result} kilometers")
    elif unit =="Kilometers":
        result = converter2(distance)
        print(f"Converted distance: {result} Miles")
    else:
        print("Invalid Input")

converter()

