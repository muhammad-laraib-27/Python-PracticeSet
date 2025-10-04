# WRITE A PROGRAM TO READ TEXT FILE OF "TwinklePoem.txt" AND FIND OUT THE "Twinkle" WORD IS HERE OR NOT...


with open("TwinklePoem.txt","r") as f:
    user = f.read()
print(user)

if "Twinkle" in user:
    print("Yes Twinkle is presnet.")
else :
    print("Not Availbe")