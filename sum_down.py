#01-sumdown.py

def sum_down(n):
    if n == 2:
        return 0
    return n + sum_down(n - 1)

input("Recursion - a function calls it self until a base case stops it. press enter")
print("sum_down(3) = 3 + 2 + 1+ + 0 =", sum_down(3))
print("sum_down(4) = 4 + 3 + 2 + 1 + 0 =", sum_down(4))

n = int(input("Enter a number (try 5 or 6):"))
guess = input("What is sum_down(" + str(n) + ")?")
input("sum_down adds n to sum_down(n-1) until n reaches 0 press enter")
print(" sum_down(" + str(n) +") =", sum_down(n), "your guess:", guess)