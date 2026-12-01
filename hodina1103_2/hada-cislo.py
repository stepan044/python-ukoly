# Úvodní instrukce
print("Mysli si číslo od 1 do 100.")
print("Odpovídej: v (větší), m (menší), s (správně)\n")


dole = 1
nahore = 100
pokusy = 0
odpoved = ""

while odpoved != "s":
   
    tip = (dole + nahore) // 2
    
   
    pokusy += 1
    
    
    print(f"Můj tip je {tip}.")
    odpoved = input("Zadej odpověď (v / m / s): ")
    
   
    if odpoved == "v":
        dole = tip + 1
    elif odpoved == "m":
        nahore = tip - 1


print(f"Uhodl jsem to! Trvalo mi to {pokusy} pokusů.")