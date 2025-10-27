
"""
Stwórz listę imion: imiona = ["Anna", "Jan", "Piotr",
"Kasia"] . Poproś użytkownika o podanie imienia do wyszukania. Użyj pętli for z
instrukcją break oraz blokiem else , aby:
Jeśli imię zostanie znalezione, wyświetlić "Znaleziono!" i przerwać pętlę.
Jeśli pętla zakończy się bez znalezienia imienia, wyświetlić "Nie znaleziono imienia na
liście.
"""

imiona = ["Anna", "Jan", "Piotr", "Kasia"]
user_name = input("Podaj imię: ")

if user_name in imiona:
    print("Znaleziono imię")
else:
    print("Imię nie występuje na liście")