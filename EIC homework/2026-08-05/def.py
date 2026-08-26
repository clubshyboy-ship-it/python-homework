def add(num_1, num_2):
    total = num_1 + num_2
    statement = f'{num_1} and {num_2} is {total}'
    print(statement)          # 只是"亮出来给人看"

result = add(2, 3)            # 屏幕上会显示 "2 and 3 is 5"
print("结果：", result)       # 结果： None
