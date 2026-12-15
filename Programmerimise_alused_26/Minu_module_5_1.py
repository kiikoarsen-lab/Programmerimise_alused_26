#1.1
def arithmetic(a: float, b: float, tehe: str) -> float | str:
    """
    Funktsioon teeb kahe arvuga aritmeetilise tehte.
    a: float, esimene arv
    b: float, teine arv
    tehe: str, tehte märk ("+", "-", "*", "/")
    """
    if tehe == "+":
        return a + b
    elif tehe == "-":
        return a - b
    elif tehe == "*":
        return a * b
    elif tehe == "/":
        return a / b
    else:
        return "Tundmatu tehe"
#1.2
def square(side: float) -> float:
    """
    Funktsioon arvutab ruudu külje pikkuse põhjal ümbermõõdu, pindala ja diagonaali.
    side: float, ruudu külje pikkus
    """
    umbermoot = 4 * side
    pindala = side ** 2
    diagonal = round(side * (2 ** 0.5), 2)
    return umbermoot, pindala, diagonal
#1.3
def season(kuu: int) -> str:
    """
    Funktsioon määrab kuu numbri (1–12) põhjal aastaaja.
    kuu: int, kuu number (1 kuni 12)
    """
    if kuu in (12, 1 ,2):
        return"talv"
    elif kuu in (3, 4 ,5):
        return "kevad"
    elif kuu in (6, 7 ,8):
        return "suvi"
    elif kuu in (9, 10 ,11):
        return "sugis"
    else:
        return "Vigane kuu number"
#1.5
def min_max(arvud: list) -> list:
    """
    Funktsioon leiab arvude loendist väikseima ja suurima arvu.
    arvud: list, arvude loend
    """
    return min(arvud), max(arvud)
#2.8
def grade(punktid: int) -> int:
    """
    Funktsioon tagastab punktide (0–100) põhjal hinde.
    punktid: int, saadud punktide arv
    """
    if punktid < 0 or punktid > 100:
        return " Vigased punktid"
    elif punktid >= 90:
        return 5
    elif punktid >= 75:
        return 4
    elif punktid >= 50:
        return 3
    else: 
        return 2