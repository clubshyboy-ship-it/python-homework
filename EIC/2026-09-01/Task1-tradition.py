#1
def one_to_twenty(a):
    if a <= 20 and a>=1:
        return True
    else:
        return False

#2
answer = input("Type:")
boolean1 = one_to_twenty(int(answer))

#3
if boolean1:
    Number_1 = int(answer)
else:
    print("No")

#4
answer = input("Type:")
boolean2 = one_to_twenty(int(answer))

#3
if boolean2:
    Number_2 = int(answer)
else:
    print("No")

if Number_1 < Number_2:
    print(f"{Number_2} is bigger than {Number_1}")
    if boolean1 and boolean2:
        print("Thank you")
