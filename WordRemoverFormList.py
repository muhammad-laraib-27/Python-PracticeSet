# WRITE A FUNCTON TO REMOVE A GIVEN WORD FROM LIST AND STRIP IT AT A SAME TIME.

def WordRemover(word):
    if word in spell:
        spell.remove(word)
        print(spell)
    else:
        print("ERROR IN FUNCTION...!")    


def WordAdder(word):
    if word not in spell:
        spell.append(word)
        print(spell)



spell = ["hello", "world", "laraib", "Asma"]
print(f"current List{spell}")
print

print("CHOOSE THE OPTION;")
print("1: Add word.\n2: Remove Word.")
option = int(input("Enter the Option 1 or 2 :"))

word = input("Type your Word :")
if option == 1:
    WordAdder(word)
elif option == 2:
    WordRemover(word)
else:
    print("ERROR IN PROGRAM...!")