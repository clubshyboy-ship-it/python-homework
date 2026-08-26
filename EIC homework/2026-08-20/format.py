# s = ['hao','you','kii','damn']
# # new = input("input:")   
# # if new in s:
# #     print("already in list")
# # else:
# #     s.append(new)
# #     print(s)

# print(s)
# a = s.pop(2)
# print(a)
# print(s)

rainbow = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]
correct = []

for i in range(7):
    color = input(f"{i+1}.Enter a color: ")
    if color in rainbow and color not in correct:
        correct.append(color)

# for i in range(len(correct)):
#     if i ==len(correct)-1:
#         print(correct[i])
#     else:
#         print(correct[i],end=",")

print(",".join(correct))
print(f"You got {len(correct)} colors correct.")

