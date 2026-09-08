fruits = {
    'apple':0.22,
    'banana':0.20,
    'orange':0.15,
    'grape':0.10
}

def formato100(a):
    return f'{a*100:.0f}%'

print('Global popularity.')

ans = input('enter your fruit:')

if ans in fruits:
    print(formato100(fruits.get(ans)),f'of people love {ans}')
else:
    print(f'{ans} is not in dic.')
print('')

# ----------
print('Dic of fruits:')
print(fruits)
print('')

print('Percentage of bananas:')
print(formato100(fruits.get("banana")))
print('')


# -------------------add mango

fruits['mango']=['0.07']
print('updated:')
print(fruits)
print('')

print('length:')
print(len(fruits))
print('')

print('check if apple exist:')
if 'apple' in fruits:
    print('Yes,apple in fruits.')
else:
    print(f'no')
    


