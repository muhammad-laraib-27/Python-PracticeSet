# IT IS A PROGRAM TO PRINT A TABLE OF A GIVEN NUMBER BY USER

def table():
    for i in range(1, 11): 
        print(f"{Num1}*{i} =",Num1*i)


print(">>>>>> NUMBER TABLE PRINTER <<<<<<")
Num1 = int(input("Enter a Number:"))
table()