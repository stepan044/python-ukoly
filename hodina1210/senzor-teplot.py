def nacti_teploty():
    dny = ["pondělí", "úterý", "středa", "čtvrtek", "pátek", "sobota", "neděle"]
    teploty = []
    i = 0
    while i < 7:
        t = float(input("Zadej teplotu pro " + dny[i] + ": "))
        teploty.append(t)
        i = i + 1
    return teploty


def prumer(teploty):
    return sum(teploty) / len(teploty)


def nejnizsi(teploty):
    nejmensi = teploty[0]
    i = 0
    while i < 7:
        if teploty[i] < nejmensi:
            nejmensi = teploty[i]
        i = i + 1
    return nejmensi


def pocet_podprumernych(teploty):
    p = prumer(teploty)
    pocet = 0
    i = 0
    while i < 7:
        if teploty[i] < p:
            pocet = pocet + 1
        i = i + 1
    return pocet


def pocet_nadprumernych(teploty):
    p = prumer(teploty)
    pocet = 0
    i = 0
    while i < 7:
        if teploty[i] > p:
            pocet = pocet + 1
        i = i + 1
    return pocet


teploty = nacti_teploty()

print("Průměrná teplota:", prumer(teploty))
print("Nejnižší teplota:", nejnizsi(teploty))
print("Podprůměrných dnů:", pocet_podprumernych(teploty))
print("Nadprůměrných dnů:", pocet_nadprumernych(teploty))