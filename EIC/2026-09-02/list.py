brands = ["Nike","Adidas","Puma","Under Armour","Reebok"]
name = ["John","Alex","Mary","Sarah"]
prices = [180,120,75,210,90]
weighs = [0.2,0.6,0.8,0.3,0.5]

for i in range(len(name)):
    print(f"{name[i]:>10}")
    print(f"{'Price':<10}{'Weight':<10}")

    def yes_ok():
        return print(f"{prices[j]:<10}{weighs[j]:<10}{'Consider':<10}")
    def not_ok():
        return print(f"{prices[j]:<10}{weighs[j]:<10}")

    for j in range(len(prices)):

        if i == 0 and weighs[j] <0.7:
            yes_ok()
        elif i == 1 and weighs[j] >=0.4 and prices[j] <= 150:
            yes_ok()
        elif i == 2 and 80 <= prices[j] <= 150:
            yes_ok()
        elif i == 3 and ((prices[j] and weighs[j]>0.6)or(prices[j]>200 and weighs[j]<0.5)):
            yes_ok()
        else:
            not_ok()
