from math import *

single_price = 20

while True:
    itemCount = float(input("Enter the number of items you want to buy:"))
    gradient_discount = 0.05 + float(float(itemCount)-1)*0.01
    top_discount = 0.1
    if itemCount < 5 and itemCount > 0:
        print(f"Discounted Total :{float(itemCount)*(single_price)*(1-gradient_discount)} ")
    else:
        print(f"normal Total :{float(itemCount)*single_price*(1-top_discount)} ")
