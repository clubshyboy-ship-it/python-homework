n = 100
divisor = 10

print(f"1 到 {n} 中能被 {divisor} 整除的数（递减输出）：")

for i in range(n, 0, -1):
    if i % divisor == 0:
        print(i)
