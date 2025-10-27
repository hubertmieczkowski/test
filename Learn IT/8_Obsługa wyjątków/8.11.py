
"""
8.11 Kalkulator indeksów listy
Napisz funkcję pobierz_element(lista, indeks), która:
próbuje zwrócić element z listy pod podanym indeksem,
obsługuje IndexError, zwracając None i wypisując komunikat „Nie ma takiego indeksu.”
obsługuje TypeError, jeśli ktoś przekaże np. napis zamiast liczby, z komunikatem „Indeks musi być liczbą.”
"""
my_list = []

def pobierz_element(lista, indeks):
    try:
        return lista[indeks]
    except IndexError:
        print("Nie ma takiego indeksu.")
        return None
    except TypeError:
        print("Indeks musi być liczbą.")

while True:
    n = int(input("Podaj wartość listy: "))
    my_list.append(n)
    if n == 0:
        break

i = int(input("Podaj wartość indeksu do wyświetlenia: "))

print(pobierz_element(my_list, i))   # Zwraca: 30
