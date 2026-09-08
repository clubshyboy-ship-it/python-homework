quantity = int(input('Please enter the quantity:'))
unit_price = int(input('Please enter the unit price: $'))
discount = 0

if quantity > 5 and unit_price >= 40:
    discount = 15
    print(f'You are entitled to a ${discount} discount.')
else:
    print('Sorry, you do not qualify for a discount.')