
"""
Mini-projekt "Formater danych": Napisz program, który poprosi użytkownika o jego imię i
nazwisko w jednej linii (np. " jan kowalski "). Program powinien:
Oczyścić zbędne białe znaki.
Sprawić, aby każde słowo zaczynało się wielką literą (metoda .title() ).
Wyświetlić sformatowane dane oraz ich długość.

"""
name_surname = input("Podaj swoje imię i nazwisko: ")

print(name_surname.title().strip(), ",długość stringa: ", len(name_surname))
