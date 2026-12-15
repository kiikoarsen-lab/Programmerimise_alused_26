while True:
    print("\ntee valik: ")
    print("1.ülesanne 1.1")
    print("2.ülesanne 1.2")
    print("3.ülesanne 1.3")
    print("4.ülesanne 1.4")
    print("5.ülesanne 1.5")
    print("5 Klassitöö 1")
    print("6 Klassitöö 2")
    print("7 Klassitöö 3")
    print("8 Klassitöö 4")
    print("9 Klassitöö 5")
    print("0. Välju")

    valik = input("Vali tegevus: ")

    if valik == "0":
        break
    elif valik =="5":
            # 1. Ostunimekiri
        # Loo list ['piim', 'leib', 'või']. 
        # Lisa lõppu juust, algusesse munad, eemalda või.
        # Sorteeri tähestiku järgi ja väljasta iga toode eraldi real numbriga.


        tooted = ["piim", 'leib', 'või']
        print("Algne nimekiri:\n", tooted)
        tooted.append("juust")
        print("Nimekiri pärast juustu lisamist:\n", tooted) 
        tooted.insert(0, "munad")
        print("Nimekiri pärast munade lisamist:\n", tooted) 
        tooted.remove('või')
        print("Nimekiri pärast või eemaldamist:\n", tooted) 
        tooted.sort()
        print("Nimekiri pärast sorteerimist:\n", tooted) 

        for i, toode in enumerate(tooted, 1):
            print(f"{i}. {toode}")
    elif valik =="6":
        # 2. Hinded
        # Antud on hinnete list.
        # Väljasta hinnete arv, keskmine (kaks komakohta), 
        # parim ja halvim hinne ning mitu viit on.
        hinnad = [3, 5, 4, 2, 5, 1, 3, 4, 5]
        print("Hunnad on:", hinnad)
        print("Hinnete arv:", len(hinnad))
        keskmine = sum(hinnad) / len(hinnad)
        print("Keskmine hinne: {:.2f}".format(keskmine))
        print("Parim hinne:", max(hinnad))
        print("Halvim hinne:", min(hinnad))
        print("Viite on:", hinnad.count(5))
    elif valik =="7":
        # 3. Nädalapäev
        # Salvesta nädalapäevade nimed listi. 
        # Küsi number 1–7 ja väljasta vastav päev ilma if…elif-ahelata, kasutades indeksit. 
        # Kontrolli, et number oleks õiges vahemikus.
        nadalapaevad = ["esmaspäev",
                        "teisipäev"
                        "kolmapäev"
                        "nelipäev"
                        "reede"
                        "laupäev"
                        "pühapäev"]
        while True:
            try:
                number = int(input("Sisesta number 1-7:"))
                if 1 <= number <= 7:
                    break
                else:
                    print("Palun sisesta number vahemikus 1-7.")
            except ValueError:
                print("See ei ole täisarv")
        print(f"{number}. päev on {nadalapaevad[number - 1]}")
    elif valik =="8":
        # 4. Viis arvu
        # Küsi kasutajalt 5 arvu ja salvesta need listi.
        # Väljasta list sisestamise järjekorras, tagurpidi ja kasvavalt sorteerituna.
        arvud = []
        for i in range(5):
            while True:
                try:
                  arv = float(input("Sisesta arv: "))
                  arvud.append(arv)
                except ValueError:
                    print("See ei ole arv.")
        print("Sisestatud arvud:", arvud)
        print("Arvud tagurpidi:", arvud[::-1])
        print("Arvud kasvavalt sorteerituna:", sorted(arvud))
        print("Arvud kahanevalt sorteerituna:", sorted(arvud, reverse=True))
    elif valik =="9":
        #5
        from random import *
        arvud = []
        for i in range(10):
            arvud.append(randint(1, 100))
        print("Juhuslikud arvud:", arvud)
        paarisarvud = []
        paaritud_arvud = []
        for arv in arvud:
            if arv % 2 == 0:
                paarisarvud.append(arv)
            else:
                paaritud_arvud.append(arv)


    elif valik == "1":
        # Ül 1.1
        nimed = ["Mati", "Kati", "Mati", "Liis", "Kati", "Jüri"]
        unikaalsed = []
        for nimi in nimed:
            if nimi not in unikaalsed:
                unikaalsed.append(nimi)
        for nimi in unikaalsed:
            print(nimi)
    elif valik == "2":
        # Ül 1.2
        vanused = [10, 16, 18, 24, 37, 50, 78]

        suurim_vanus = max(vanused)
        väikseim_vanus = min(vanused)
        kogusumma = sum(vanused)
        keskmine = kogusumma / len(vanused)
        print("Vanuste loend:", vanused)
        print("Suurim vanus:", suurim_vanus)
        print("Väikseim vanus:", väikseim_vanus)
        print("Kogusumma:", kogusumma)
        print("Keskmine vanus:", round(keskmine, 2))
    elif valik == "3":
        #Ül 1.3
        arvud = [18, 19, 32, 41, 52, 12]
        for arv in arvud:
            print("*" * arv)
    elif valik == "4":
        #Ül 1.4
        arvus = [4, 10, 2, 8]
        suurim = max(arvus)
        tulemus = suurim / len(arvus)
        index = arvus.index(suurim)
        arvus[index] = tulemus
        print(arvus) 
    elif valik == "5":
        #Ül 1.5
        import random
        vastused = ["Jah, kindlasti!", "Jah!", "Võib-olla!", "Ei!"]
        kusimus = input("Esita oma küsimus: ")
        vastus = random.choice(vastused)
        print(vastus)
    else:
        print("Vale valik")

         
