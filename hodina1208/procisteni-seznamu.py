def filtr_primy_pristup(seznam):
    nove_s = []
    i = 0
    while i < len(seznam):
        vybrany_prvek = seznam[i]
        if vybrany_prvek >= 0:
            nove_s.append(vybrany_prvek)
        i += 1
    return nove_s
s = [3, -5, -1, 2, 9, -3, -5, 4, 0]
print(s)

pocitadlo = 1 
pocet_prvku = len(s)
while pocitadlo <= pocet_prvku:
    prvek = s.pop(0)
    if prvek >= 0:
        s.append(prvek)
    pocitadlo += 1

print(s)