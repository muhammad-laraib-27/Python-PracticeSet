# WRITE A FUNCTION TO PRINT SUM OF n NUMBERS USING RECURSIVE FUNCTION.

def sum(n):
    if n == 1:
        return 1
    return sum(n-1) + n

n = int(input("Enter number;"))
sum(n)
print(sum(n))