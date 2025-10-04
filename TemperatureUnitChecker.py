#WRITE A PROGRAM USING FUNCTIONS TO CONVERT TEMPERATURE IN OTHER UNITS.


def fahrenheit(temp):
    # °F=(°C×1.8)+32 °F   FORMULA TO CONVERT CELSIUS INTO FAHRENHEIt.
    F = (temp*1.8)+32

    print(f"The temperature is {F}°F. Given Temperature is {temp}°C.")


def celsius(temp):
    # °C=(°F−32)÷1.8    FORMULA TO CONVERT FAHRENHEIT INTO CELSIUS.
    C = (temp-32)/1.8

    print(f"The Temperature is {C}°C. Give Temperature is {temp}°F.")




print("Please Select the Option;")
print("1: Convert Celsius to fahrenheit.\n2: Convert fahrenheit to celsius.")

option = int(input("Enter option. 1 or 2 :"))
temp = int(input("Enter the Temperature:"))


if option == 1:
    fahrenheit(temp)
elif option == 2:
    celsius(temp)
else:
    print("ERROR...!")

