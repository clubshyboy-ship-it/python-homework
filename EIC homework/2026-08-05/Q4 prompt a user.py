amount = int(input('Please enter the amount of the purchase: '))

if amount <= 0:
    print("ERROR!!")
elif amount <200:
    discount = 0*amount
elif amount < 500:
    discount = 0.5*amount
elif amount < 1000:
    discount = 0.10*amount
elif amount > 1000:
    discount = 0.2*amount

total=amount-discount
print(f"{"Purchase Amount":20}{"Discount":10}{"Total":10}")
print(f"${amount:<19.2f}${discount:<9.2f}\t${total:<9.2f}")