
"""
Napisz program, który prosi użytkownika o podanie dwóch liczb, a
następnie wyświetla wynik ich dodawania, odejmowania, mnożenia i dzielenia. Pamiętaj o
konwersji typów z input()
"""

first_number = float(input("Podaj pierwszą cyfrę: "))
second_number = float(input("Podaj drugą cyfrę: "))

add = first_number + second_number
sub = first_number - second_number
multi = first_number * second_number
div = first_number / second_number

print("Wynik dodawania: ", add)
print("Wynik odejmowania: ", sub)
print("Wynik mnożenia: ", multi)
print("Wynik dzielenia: ", div)