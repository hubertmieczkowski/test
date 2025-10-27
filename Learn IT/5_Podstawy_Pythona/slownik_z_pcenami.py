
"""
Utwórz słownik oceny, w którym kluczami będą nazwy przedmiotów (np. "matematyka", "polski", "angielski"), a wartościami – oceny.
 Wyświetl średnią ze wszystkich ocen.
 Rozbuduj program kalkulator średniej z poprzednich lekcji. Dodaj nastepujące funkcjonalności:
Zapytaj użytkownika co chcesz zrobić:
1 - dodać przedmiot
2 - dodać ocene
3 - policz srednia z przedmiotu
4 - policz średnią ogólną
5 - zakoncz
Na podstawie wybranego polecenia wykonaj opisana operacje i zapytaj użytkownika ponownie. Do czasu az zdecyduje sie zakonczyc działanie programu
"""

oceny = {
    "Matematyka" : [5,5,4,3,4,5],
    "Polski" : [4,5,6,2,3,5,1],
    "Fizyka" : [4,3,3,4],
    "Geografia" : [4,4,3,2,1,5]

}  

def dodaj_przedmiot():
    przedmiot = input("Podaj nazwę przedmiotu: ").capitalize()
    if przedmiot in oceny:
        print("Ten przedmiot już istnieje.")
    else:
        oceny[przedmiot] = []
        print(f"Dodano przedmiot: {przedmiot}")

def dodaj_ocene():
    przedmiot = input("Podaj nazwę przedmiotu, do którego chcesz dodać ocenę: ").capitalize()
    if przedmiot not in oceny:
        print("Taki przedmiot nie istnieje. Najpierw go dodaj.")
    else:
        try:
            ocena = float(input("Podaj ocenę (1-6): "))
            if 1 <= ocena <= 6:
                oceny[przedmiot].append(ocena)
                print(f"Dodano ocenę {ocena} do przedmiotu {przedmiot}.")
            else:
                print("Ocena musi być w zakresie od 1 do 6.")
        except ValueError:
            print("Podaj poprawną liczbę.")

def srednia_przedmiotu():
    przedmiot = input("Podaj nazwę przedmiotu: ").capitalize()
    if przedmiot not in oceny:
        print("Taki przedmiot nie istnieje.")
    elif len(oceny[przedmiot]) == 0:
        print("Brak ocen dla tego przedmiotu.")
    else:
        srednia = sum(oceny[przedmiot]) / len(oceny[przedmiot])
        print(f"Średnia ocen z {przedmiot}: {round(srednia, 2)}")

def srednia_ogolna():
    srednie_przedmiotow = []

    for przedmiot, lista in oceny.items():
        if len(lista) > 0:
            srednia = sum(lista) / len(lista)
            srednie_przedmiotow.append(srednia)
        else:
            print(f"{przedmiot}: brak ocen — pomijam w obliczeniach.")

    if len(srednie_przedmiotow) == 0:
        print("Brak ocen do obliczenia średniej ogólnej.")
    else:
        srednia_ogolna = sum(srednie_przedmiotow) / len(srednie_przedmiotow)
        print(f"Średnia ogólna: {round(srednia_ogolna, 2)}")

def wyswietl_wszystko():
    for przedmiot, ocena in oceny.items():
        print(f"{przedmiot}: {ocena}")

while True:
    print("\n Kalkulator Średnich ")
    print("1 - Dodaj przedmiot")
    print("2 - Dodaj ocenę")
    print("3 - Policz średnią z przedmiotu")
    print("4 - Policz średnią ogólną")
    print("5 - Wyświetl przedmioty i oceny")
    print("6 - Zakończ")
    
    wybor = input("Wybierz opcję: ")
    
    if wybor == "1":
        dodaj_przedmiot()
    elif wybor == "2":
        dodaj_ocene()
    elif wybor == "3":
        srednia_przedmiotu()
    elif wybor == "4":
        srednia_ogolna()
    elif wybor == "5":
        wyswietl_wszystko()
    elif wybor == "6":
        print("Koniec programu. Do widzenia!")
        break
    else:
        print("Niepoprawny wybór, spróbuj ponownie.")

