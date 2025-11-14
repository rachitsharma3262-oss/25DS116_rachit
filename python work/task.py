import random
def task():
    num = random.randint(-10,40)
    if num > 0 :
        print(f"it is a positive integer{num}")
    else :
        print(f"it is not a positive integer{num}")

    num1 = random.randint(1,30)

    if num1 % 5 == 0:
        print(f"it is a divisible by 5{num1}")
    else :
        print(f"it is not divisible by 5{num1}")

    num2 = random.randint(1,50)
    if num2 % 2 == 0 :
        print(f"it is even{num2}")
    else :
        print(f"it is odd{num2}")

task()   