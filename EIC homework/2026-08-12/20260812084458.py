


''''''
def judge(name,score):
    if score >= 50 and score <= 100:
        print(f"{name} {score} is a passed")
    elif score >= 0 and score < 50:
        print(f"{name} {score} is not a passed,50 is a pass.")
    else:
        print("Enter a  number within 0-100")

def ask_judge():
    name = input("What is your name?")
    score = int(input("What is your score?"))
    judge(name,score)

ask_judge()
ask_judge()
ask_judge()
ask_judge()

