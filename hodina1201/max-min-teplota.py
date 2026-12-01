def najdi_max_min_teplot(teploty):
    
    if len(teploty) == 0:
        return None, None
        
   
    maximum = teploty[0]
    minimum = teploty[0]
    
    i = 1
    while i < len(teploty):
      
        if teploty[i] > maximum:
            maximum = teploty[i]
            
        if teploty[i] < minimum:
            minimum = teploty[i]
            
        i += 1
        
    return maximum, minimum


zaznamy_teplot = [18.5, 21.0, 14.2, 25.6, 12.0, 19.3]


nejvyssi, nejnizsi = najdi_max_min_teplot(zaznamy_teplot)

print("Naměřené teploty:", zaznamy_teplot)
print(f"Nejvyšší teplota: {nejvyssi}")
print(f"Nejnižší teplota: {nejnizsi} ")