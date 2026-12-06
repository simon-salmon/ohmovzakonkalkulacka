velicina = ""
vysledok = 0
vysledky_list = []

while velicina.lower() != "n":
    velicina = input('Zadajte prosim "U" pre napatie, "I" pre prud alebo "R" pre odpor. (n pre exit): ')
    if velicina.upper() == "U":
        R, I = map(float, input('Zadajte dany odpor a dany prud vo formate (R I): ').split())
        if R == 0:
            print("Odpor nesmie byt 0")
            input("Tuknite Enter aby ste pokracovali")
        else:
            vysledok = f"{(R * I):.3f}V"
            velicina = input('Chcete pokracovat(y/n)? (n pre exit): ')
            vysledky_list.append(vysledok)
    if velicina.upper() == "I":
        U, R = map(float, input('Zadajte dane napatie a dany odpor vo formate (U R): ').split())
        if R == 0:
            print("Odpor nesmie byt 0")
            input("Tuknite Enter aby ste pokracovali")
        else:
            vysledok = f"{(U / R):.3f}A"
            velicina = input('Chcete pokracovat(y/n)? (n pre exit): ')
            vysledky_list.append(vysledok)
    if velicina.upper() == "R":
        U, I = map(float, input('Zadajte dane napatie a dany prud vo formate (U I): ').split())
        if I == 0:
            print("Prud nesmie byt 0")
            input("Tuknite Enter aby ste pokracovali")
        else:
            vysledok = f"{(U / I):.3f}OHM"
            velicina = input('Chcete pokracovat(y/n)? (n pre exit): ')
            vysledky_list.append(vysledok)

if len(vysledky_list) >= 1:
    for i in range(len(vysledky_list)):
        print(f"VYSLEDOK {i + 1}: {vysledky_list[i]}")
else: 
    print("Dovidenia!")