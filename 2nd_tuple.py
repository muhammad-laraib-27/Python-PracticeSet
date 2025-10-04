Num1 = (1,2,343,454,43,3,4,4,3,4,2,2,3445,)

total = 0

for t in Num1:
    total += t

print(total)
print(type(Num1))
print(len(Num1))
print(max(Num1))

for i in Num1:
    if Num1.count(i) > 1:
        print(i)