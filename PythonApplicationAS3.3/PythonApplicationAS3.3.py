
print("*** Arvu numbrid ***") #parandasin " märgi
print()
while True:
    try:
        arv = abs(int(input("Sisesta täisarv => ")))
        break
    except ValueError:
        print("See ei ole täisarv")

if arv == 0:
    print("Nulliga pole mõtet midagi teha")
else:
    kogus = 0
    summa = 0 # võtsin lisa = ära sest kaks == võrdleb ja meil pole seda vaja
    suurim = 0 #lisasin selle et ta leiaks suurima numbri
    b = arv

    while b > 0:
        number = b % 10
        summa += number
        kogus += 1

        if number > suurim: # võrdleme igat numbrit kuni leiame suurima
         b = b // 10
    print("Arvus on", kogus, "numbrit") # siit puudus koma "," sõnade vahelt
    print("Numbrite summa:", summa)
    print("suurim number:", suurim) #see näitab tulemust ekraanil