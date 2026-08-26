ask = input("shall we begin????y/n")

if ask =="y":
    print("type 3 numbers")
    one = float(input("Please enter fisrt number:"))
    two = float(input("Please enter second number:"))
    three = float(input("Please enter third number:"))
    result = 100-one-two-three
    print(f"The 3 numbers deducted from 100 is:{result}")
else:
    print("byyyyyyyyyye")
