
"""
Stwórz funkcję rejestruj_uzytkownika(wiek) , która rzuca własnym,
zdefiniowanym przez Ciebie wyjątkiem WiekNiepoprawnyError , jeśli wiek jest mniejszy niż
18. Napisz kod, który wywołuje tę funkcję i obsługuje ten wyjątek
"""

class WiekNiepoprawnyError(Exception):
   
    pass


def rejestruj_uzytkownika(wiek):
    if wiek < 18:
        raise WiekNiepoprawnyError("Rejestracja nieudana - musisz mieć co najmniej 18 lat.")
    else:
        print("Rejestracja zakończona sukcesem!")


try:
    wiek = int(input("Podaj swój wiek: "))
    rejestruj_uzytkownika(wiek)

except ValueError:
    print("Błąd: Wiek musi być liczbą całkowitą.")
except WiekNiepoprawnyError as e:
    print("Błąd:", e)
else:
    print("Witaj w systemie!")
finally:
    print("Dziękujemy za skorzystanie z programu.")