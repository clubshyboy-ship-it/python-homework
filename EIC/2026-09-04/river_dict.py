dic = { 'name':'Nile',
        'length':'6650km',
        'continent':'Africa'
        }
# output results should looks like this:
# 6650km

# name
# length
# continent

# Nile
# 6650km
# Africa

# name Nile
# length 6650km
# continent Africa

# print(dic['length'])
# print('')

# for i in dic.keys():
#     print(i)
# print('')

# for i in dic.values():
#     print(i)

# ① 取单个值 + 遍历所有键
print(dic['length'])
for key in dic:
    print(key)
print('')

# ② 只要值
for value in dic.values():
    print(value)
print('')

# ③ 键值对
for key, value in dic.items():
    print(key, value)

