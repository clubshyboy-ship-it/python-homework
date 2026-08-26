import math

# x=11
# y=2
# for i in range(1,x,y):
#     if i < x-y:
#         print(i,end=",")
#     else:
#         print(i)

# for i in range(1,6,1):
#     j = i+8
#     print(f"{i} * {j} = {i*j}")

# 穷举1-100内所有质数
for i in range(2, 100):
    is_prime = True  
    for j in range(2, int(i ** 0.5) + 1):
        if i % j == 0:
            # 能被整除，不是质数
            is_prime = False
            break  # 无需继续判断，直接跳出内层循环
    if is_prime:
        print(i, end=" ")




