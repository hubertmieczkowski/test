
"""
Stwórz funkcję analiza_listy(lista: list[int]) , która
przyjmuje listę liczb i zwraca krotkę zawierającą trzy wartości: minimum, maksimum i sumę
elementów z listy
"""

def analiza_listy(lista: list[int]) -> tuple[int, int, int]:
   
    if not lista:
        return (0, 0, 0)  # jeśli lista jest pusta, zwracamy wartości domyślne
    return (min(lista), max(lista), sum(lista))