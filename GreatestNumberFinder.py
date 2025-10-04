# WRITE A PROGRAM USING FUNCTION TO FIND GREATEST OF THREE NUMBERS.


def GreatestNumberFinder(n1, n2, n3):

    if n1 > n2 and n1 > n3:
        print(f"The 1st Number {n1} is Greater.")
    elif n2 > n1 and n2 > n3:
        print(f"The 2nd Number {n2} is Greater.")
    else:
        print(f"The 3rd Number {n3} is Greater.")



Num1 = int(input("Enter your 1st Number:"))
Num2 = int(input("Enter you 2nd Number:"))
Num3 = int(input("Enter you 3rd Number:"))

GreatestNumberFinder(Num1, Num2, Num3)