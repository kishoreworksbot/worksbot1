try:
    num = 10
    result = num / 0
    print(result)
except ZeroDivisionError:
    print("You cannot divide by zero.")