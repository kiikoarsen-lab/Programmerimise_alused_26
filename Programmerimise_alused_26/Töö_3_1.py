+ACM- 1+/g8- Sisestatakse 15 arvu.
+ACM- M+AOQA5A-rata, mitu neist on t+AOQ-isarvud.


from math import +AF8-PositiveInteger


for i in range(15):
    try:
        arv +AD0- float(input(f+ACIAew-i+-1+AH0-. arv: +ACI-))
        if arv.is+AF8-integer():
            print(f+ACIAew-arv+AH0- on t+AOQ-isarv.+ACI-)
        else:
            print(f+ACIAew-arv+AH0- ei ole t+AOQ-isarv.+ACI-)
    except ValueError:
        print(+ACI-Palun sisestage arv+ACI-)

+ACM-while kasutades
i +AD0- 0
while i +ADw- 15:
    try:
        arv +AD0- float(input(f+ACIAew-i+-1+AH0-. arv: +ACI-))
        if arv.is+AF8-integer():
            print(f+ACIAew-arv+AH0- on t+AOQ-isarv.+ACI-)
        else:
            print(f+ACIAew-arv+AH0- ei ole t+AOQ-isarv.+ACI-)
    except ValueError:
        print(+ACI-Palun sisestage arv+ACI-)
    i +-+AD0- 1
+ACM-While True ja break kasutades
while True:
    try:
        arv +AD0- float(input(f+ACIAew-i+-1+AH0-. arv: +ACI-))
        if arv.is+AF8-integer():
            print(f+ACIAew-arv+AH0- on t+AOQ-isarv.+ACI-)
        else:
            print(f+ACIAew-arv+AH0- ei ole t+AOQ-isarv.+ACI-)
        i +-+AD0- 1
        if i+AD0APQ-15:
            break
    except ValueError:
        print(+ACI-Palun sisestage arv+ACI-)

+ACM- 2+/g8- K+APw-si kasutajalt arv A ja 
+ACM- leia k+APU-igi naturaalarvude summa vahemikus 1 kuni A.
try:
    A +AD0- int(input(+ACI-Sisesta arv A: +ACI-))
    summa +AD0- 0
    for i in range(1, A +- 1):
        summa +-+AD0- i
        print(f+ACI-Summa vahemiks 1 kuni +AHs-A+AH0- on +AHs-summa+AH0-.+ACI-)
except ValueError:
    print(+ACI-Palun sisestage t+AOQ-isarv.+ACI-)
+ACM- 3+/g8- Sisestatakse 8 arvu.
+ACM- Leida nende korrutis (ainult positiivsete arvude puhul).
korrutis+AD0-1
for i in range(8):
    try:
        arv +AD0- float(input(f+ACIAew-i +- 1+AH0-.arv:+ACI-))
        if arv +AD4- 0:
            korrutis +ACoAPQ- arv
    except ValueError:
        print(+ACI-Palun sisetage arv.+ACI-)
print(f+ACI-Positiivsete arvude korritis on +AHs-korrutis+AH0-.+ACI-)
+ACM- 4+/g8- Koosta programm, mis v+AOQ-ljastab ekraanile arvude ruudud vahemikus 10 kuni 20.
for i  in range(10, 21):
    print(f+ACIAew-i+AH0Cxw-2 +AD0- +AHs-i+ACoAKg-2+AH0AIg-)
+ACM-while
while i +ADwAPQ- 20:
    print(f+ACIAew-i+AH0Cxw-2 +AD0- +AHs-i+ACoAKg-2+AH0AIg-)
    i +-+AD0- 1
+ACM- 6+/g8- Klaviatuurilt sisestatakse N arvu.
+ACM- Koosta programm, mis m+AOQA5A-rab sisestatud arvude seast:
+ACM- negatiivsete arvude arvu,
+ACM- positiivsete arvude arvu,
+ACM- nullide arvu.
+ACM- (N v+AOQA5A-rtus sisestatakse klaviatuurilt.)
try:
    N +AD0- int(input(+ACI-Sisesta arvude kogus N: +ACI-))
    negatiivsed +AD0- 0
    positiivsed +AD0- 0
    nullid +AD0- 0
    for i in range(N):
        try:
            arv +AD0- float(input(f+ACIAew-i +- 1+AH0-. arv: +ACI-))
            if arv +ADw- 0:
                negatiivsed +-+AD0- 1
            elif arv +AD4- 0:
                positiivsed +-+AD0- 1
            else:
                nullid +-+AD0- 1
        except ValueError:
            print(+ACI-Palun sisestage arv.+ACI-)
    print(f+ACI-Negatiivsete arvude arv: +AHs-negatiivsed+AH0AIg-)
    print(f+ACI-Positiivsete arvude arv: +AHs-positiivsed+AH0AIg-)
    print(f+ACI-Nullide arv: +AHs-nullid+AH0AIg-)
except ValueError:
    print(+ACI-Palun sisestage t+AOQ-isarv.+ACI-)
+ACM- 7+/g8- V+AOQ-ljastada ekraanile arvud,
+ACM- mis on K-ga jaguvad vahemikust +AFs-A, B+AF0-.
            

da