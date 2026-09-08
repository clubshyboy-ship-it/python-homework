itemCount = input("Enter the number of items you want to buy:")
company = input("Enter the company:")
price =22.5
benefit = 0.1
if company == "The Lab Depot":
    print(f"Discounted Total :{float(itemCount)*(price)*(1-benefit)} ")
else:
    print(f"normal Total :{float(itemCount)*price} ")