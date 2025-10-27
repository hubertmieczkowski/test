
"""
Napisz funkcję przetworz_dane(dane) , która w bloku
try...except łapie KeyError (np. przy próbie dostępu do nieistniejącego klucza w
słowniku), loguje go, a następnie rzuca ( raise ) nowy, własny wyjątek
BladPrzetwarzaniaDanychError z informacją, którego klucza brakowało


def ustaw_wiek(wiek: int):
if not isinstance(wiek, int):
raise TypeError("Wiek musi być liczbą całkowitą.")
if wiek < 0:
raise ValueError("Wiek nie może być ujemny.")
print(f"Wiek ustawiony na {wiek}.")
try:
ustaw_wiek(-5)
except ValueError as e:
print(f"Błąd logiki: {e}")
try:
wynik = 10 / 0
except ZeroDivisionError as e:
print(f"Loguję błąd: {e}") # np. zapis do pliku z logami
raise # Rzucam ten sam wyjątek ponownie, aby wyższy poziom programu mógł
go obsłużyć
"""

class BladPrzetwarzaniaDanychError(Exception):
   
    pass


def przetworz_dane(dane):
    try:
        wartosc = dane["wiek"]  
        print(f"Przetwarzanie danych... Wiek: {wartosc}")

    except KeyError as e:
        brakujacy_klucz = e.args[0]
        print(f"LOG: Brak klucza '{brakujacy_klucz}' w danych wejściowych.")
        raise BladPrzetwarzaniaDanychError(f"Błąd przetwarzania danych — brakujący klucz: '{brakujacy_klucz}'")


try:
    dane_uzytkownika = {"imie": "Anna", "nazwisko": "Nowak"}  # brak klucza "wiek"
    przetworz_dane(dane_uzytkownika)

except BladPrzetwarzaniaDanychError as e:
    print("Błąd:", e)