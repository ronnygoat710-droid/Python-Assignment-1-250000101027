# Assignment 1 - Question 20
a = int(input("Enter the dividend: "))
b = int(input("Enter the divisor (non-zero): "))
if b != 0:
    print("Quotient =", a // b)
    print("Remainder =", a % b)
else:
    print("Division by zero is not allowed.")
