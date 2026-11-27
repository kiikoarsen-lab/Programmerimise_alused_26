# Variant 5 - Liigaasta, kütus ja kohvik
#
# Parandused:
# 1. Parandasin jutumärgid ja koolonid.
# 2. Muutsin aasta arvuks int().
# 3. Parandasin liigaasta tingimuse: aasta jagub 400-ga
# või jagub 4-ga, aga ei jagu 100-ga.
# 4. Parandasin kütusekulu valemi:
# liitrid / km * 100.
# 5. Parandasin kütusekulu tingimused ja elif kasutamise.
# 6. Parandasin kliendikaardi kontrolli: kasutan or ja lower().
# 7. Parandasin tasuta magustoidu tingimuse ja else.
# 8. Lisasin try/except vigase sisendi kaitseks.
# 9. Lisasin menüü, veebruari päevade arvu
# ja positiivsete km ning liitrite kontrolli.

def liigaasta():
print("Liigaasta kontroll")

try:
aasta = int(input("Sisesta aasta => "))

if aasta % 400 == 0 or (aasta % 4 == 0 and aasta % 100 != 0):
print("Liigaasta")
print("Veebruaris on 29 päeva")
else:
print("Tavaline aasta")
print("Veebruaris on 28 päeva")

except ValueError:
print("Vigane sisend! Sisesta täisarv.")


def kütusekulu():
print("Kütusekulu")

try:
km = float(input("Sisesta läbitud kilomeetrid => "))
liitrid = float(input("Sisesta kulunud kütus (l) => "))

if km <= 0 or liitrid <= 0:
print("Kilomeetrid ja liitrid peavad olema suuremad kui 0.")
return

kulu = liitrid / km * 100

print("Kulu 100 km kohta:", round(kulu, 1), "l")

if kulu < 5:
print("Säästlik auto")
elif kulu <= 8:
print("Keskmine kulu")
else:
print("Suur kulu")

except ValueError:
print("Vigane sisend! Sisesta arv.")


def kohvik():
print("Kohviku arve")

try:
summa = float(input("Sisesta arve summa => "))

if summa < 0:
print("Summa ei tohi olla negatiivne.")
return

kaart = input("Kas sul on kliendikaart (jah/ei)? => ").lower()

if kaart == "jah":
summa = summa * 0.9

print("Maksta:", round(summa, 2), "€")

if summa >= 30:
print("Saad tasuta magustoidu!")
else:
print("Tasuta magustoiduni on puudu",
round(30 - summa, 2), "€")

except ValueError:
print("Vigane sisend! Sisesta arv.")


# Menüü
print("Vali programm:")
print("1 - Liigaasta kontroll")
print("2 - Kütusekulu")
print("3 - Kohviku arve")

valik = input("Sisesta valik (1-3) => ")

if valik == "1":
liigaasta()
elif valik == "2":
kütusekulu()
elif valik == "3":
kohvik()
else:
print("Vigane valik")


23:02
# Variant 6 - Suurim arv, valuuta ja jõusaal
#
# Parandused:
# 1. Parandasin jutumärgid, sulud ja koolonid.
# 2. Muutsin kõik arvud float() abil arvudeks.
# 3. Parandasin suurima arvu tingimused ja loogika.
# 4. Lisasin vähima arvu leidmise min() abil.
# 5. Parandasin USD arvutuse: summa * 1.08.
# 6. Parandasin valuuta kontrolli or asemel õigeks.
# 7. Parandasin GBP võrdluse ja = asemel ==.
# 8. Parandasin jõusaali vanuse ja tudengi tingimused.
# 9. Lisasin try/except vigase sisendi kaitseks.
# 10. Lisasin menüü ja summa positiivsuse kontrolli.

def suurim_arv():
print("Suurim arv")

try:
a = float(input("Sisesta 1. arv => "))
b = float(input("Sisesta 2. arv => "))
c = float(input("Sisesta 3. arv => "))

suurim = max(a, b, c)
vaikim = min(a, b, c)

print("Suurim on", suurim)
print("Vähim on", vaikim)

except ValueError:
print("Vigane sisend! Sisesta arv.")


def valuutavahetus():
print("Valuutavahetus")

try:
summa = float(input("Sisesta summa eurodes => "))

if summa <= 0:
print("Summa peab olema suurem kui 0.")
return

valuuta = input("Sisesta valuuta (USD/GBP) => ").upper()

if valuuta == "USD":
print("Saad", round(summa * 1.08, 2), "USD")
elif valuuta == "GBP":
print("Saad", round(summa * 0.85, 2), "GBP")
else:
print("Tundmatu valuuta")

except ValueError:
print("Vigane sisend! Sisesta arv.")


def jõusaal():
print("Jõusaali kuutasu")

try:
vanus = int(input("Sisesta vanus => "))
tudeng = input("Kas oled tudeng (jah/ei)? => ").lower()

if vanus < 0:
print("Vigane vanus")
elif vanus < 16:
print("Alla 16-aastased jõusaali ei pääse")
elif vanus >= 65:
print("Kuutasu: 20 €")
elif tudeng == "jah":
print("Kuutasu: 25 €")
else:
print("Kuutasu: 40 €")

except ValueError:
print("Vigane sisend! Sisesta täisarv.")


# Menüü
print("Vali programm:")
print("1 - Suurim arv")
print("2 - Valuutavahetus")
print("3 - Jõusaali kuutasu")

valik = input("Sisesta valik (1-3) => ")

if valik == "1":
suurim_arv()
elif valik == "2":
valuutavahetus()
elif valik == "3":
jõusaal()
else:
    print("Vigane valik")

