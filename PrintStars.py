# WRITE A FUNCTION TO PRINT A PATTERN BY USING GIVEN NUMBER BY USER.
'''
*****
****
***
**
*
'''

def stars(n):
    i = 0
    while i <= n:
        print("*"*n)
        n -= 1


Num1 = int(input("Enter Number :"))
stars(Num1)