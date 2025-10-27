
"""
Stwórz funkcję oblicz_srednia(lista_ocen) , która zwraca średnią z
listy. Użyj assert , aby upewnić się, że przekazana lista nie jest pusta

def oblicz_znizke(cena, procent_znizki):
# Sprawdzamy założenie programisty: zniżka musi być sensowna
assert 0 <= procent_znizki <= 100, "Procent zniżki musi być między 0 a
100"
return cena * (procent_znizki / 100)
# To zadziała
print(oblicz_znizke(100, 20))
# To rzuci AssertionError
# print(oblicz_znizke(100, 110))
"""

def oblicz_srednia(lista_ocen):
    
    assert len(lista_ocen) > 0, "Lista ocen nie może być pusta!"

    srednia = sum(lista_ocen) / len(lista_ocen)
    return srednia


try:
    oceny = [5, 4, 3, 5, 4]
    wynik = oblicz_srednia(oceny)
    print(f"Średnia ocen: {wynik:.2f}")

    pusta_lista = []
    print(oblicz_srednia(pusta_lista))  # spowoduje błąd asercji

except AssertionError as e:
    print("Błąd:", e)