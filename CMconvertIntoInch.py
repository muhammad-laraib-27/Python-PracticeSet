# WRITE A  PROGRAM THAT CONVERT CENTIMETERS INTO INCHES AND INCHES INTO CENTIMETERES.

def centimeters(n):
    # Centimeters = Inches × 2.54   FORMULA OF CONVERTING  INCHES INTO CENTIMETERS.
    centi = n * 2.54
    print(f"The Centimeters is {centi}cm. Given Inches is {n}inch.")


def inches(n):
    # Inches = Centimeters ÷ 2.54   FORMULA OF CONVERTING CENTIMETERS INTO INCHES.
    inch = n / 2.54
    print(f"The Inches is {inch}inch. Given Centimeters is {n}cm.") 



print("CHOOSE THE OPTION;")
print("1: Convert Centimeter into Inches.\n2: Convert Inches into Centimeters.")
option = int(input("Enter the Option 1 or 2 :"))

Num1 = float(input("Enter the Number :"))

if option == 1:
    inches(Num1)
elif option == 2:
    centimeters(Num1)
else:
    print("ERROR...!")