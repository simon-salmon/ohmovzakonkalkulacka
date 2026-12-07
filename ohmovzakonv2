vysledok = 0
vysledky_list = []
riadok = ""
velicina = ""

while riadok.lower() != "n": 
    riadok = input("Zadaj výpočet (n pre exit): ").strip()
    if riadok != "n" and len(riadok.split()) == 3:
        velicina, prvahodnota, druhahodnota = riadok.split()  
        prvahodnota = float(prvahodnota)
        druhahodnota = float(druhahodnota)  
    elif len(riadok.split()) < 3 and riadok != "n":
        print("Este raz. (n pre exit)")
        velicina = ""
    if velicina.upper() == "U":
        if prvahodnota == 0 or druhahodnota == 0:
            print("Odpor/Prud nesmie byt 0")
            input("Tuknite Enter aby ste pokracovali")
        else:
            vysledok = f"{(prvahodnota * druhahodnota):.3f}V"
            velicina = input('Chcete pokracovat(y/n)? (n pre exit): ')
            riadok = velicina
            vysledky_list.append(vysledok)
    if velicina.upper() == "I":
        if prvahodnota == 0 or druhahodnota == 0:
            print("Napatie/Odpor nesmie byt 0")
            input("Tuknite Enter aby ste pokracovali")
        else:
            vysledok = f"{(prvahodnota / druhahodnota):.3f}A"
            velicina = input('Chcete pokracovat(y/n)? (n pre exit): ')
            riadok = velicina
            vysledky_list.append(vysledok)
    if velicina.upper() == "R":
        if prvahodnota == 0 or druhahodnota == 0:
            print("Napatie/Prud nesmie byt 0")
            input("Tuknite Enter aby ste pokracovali")
        else:
            vysledok = f"{(prvahodnota / druhahodnota):.3f}OHM"
            velicina = input('Chcete pokracovat(y/n)? (n pre exit): ')
            riadok = velicina
            vysledky_list.append(vysledok)

if len(vysledky_list) >= 1:
    for i in range(len(vysledky_list)):
        print(f"VYSLEDOK {i + 1}: {vysledky_list[i]}")
else: 
    print("Dovidenia!")
