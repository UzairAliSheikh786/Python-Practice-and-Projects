def recur(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * recur(n - 1)

a = int(input("ENTER A NUMBER TO GET ITS FACTORIAL: "))
result = recur(a)
print(f"THE FACTORIAL OF {a} is {result}")
