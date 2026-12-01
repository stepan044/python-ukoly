# priklad na seznam - tydeni teploty

teploty = [2, 5.3, 7.5, 10.2, 8.2, -5.3]
teploty.append(-10)
teploty.sort
teploty.reverse
print(teploty)

print(teploty[0])            # 0 je index (vypise prvni prvek seznamu)
print(teploty[3])

#algoritmus prumerne tydenni teploty
soucet = 0 
i = 0
while i < len(teploty):
    soucet += teploty[i]
    i += 1
print (soucet / len(teploty))

print(f"teplota posledni den: {teploty[len(teploty)-1]}")
print(f"teplota posledni den: {teploty[-1]}")

i = len(teploty)
while i > 0:
    i -= 1
    print(teploty[i])

i = -1 
while i > -len(teploty):
    print(teploty[i])
    i -= 1
