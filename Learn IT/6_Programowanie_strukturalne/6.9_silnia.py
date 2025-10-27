
"""
Napisz funkcję silnia(n: int) -> int , która oblicza silnię liczby n
w sposób rekurencyjny (czyli wywołując samą siebie). Pamiętaj o warunku bazowym: silnia
z 0 to 1. (Wzór: n! = n * (n-1)! 
"""

n = int(input("Podaj liczbę: "))

def silnia(n: int) -> int:

    if n == 0:
        return 1

    return n * silnia(n - 1)

print(silnia(n))