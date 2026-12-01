print("*** Arvu numbrid ***") #sisesta topeltjutumärk "
print()
while True:
    try:
        arv = abs(int(input("Sisesta täisarv => "))) #sisesta sulg
        break
    except ValueError: # sisesta :
        print("See ei ole täisarv")
if arv == 0: #sisesta ==
    print("Nulliga pole mõtet midagi teha")
else:
    kogus = 0
    summa = 0 #eemalda võrdusmärk
    suurim = 0
    b = arv
    while b > 0:
        number = b % 10
        if number > suurim:
            suurim = number
        summa += number # sisesta +=
        kogus += 1
        b = b // 10 #määra õige taane
    print("Arvus on", kogus, "numbrit") # pane koma pärast kogus , 
    print("Numbrite summa:", summa)
    print("Suurim number:", suurim) #väljasta suurim number

