
"""
Napisz program, który w pętli prosi użytkownika o podanie dwóch
liczb i operacji ( + , - , * , / ). Zaimplementuj pełną obsługę błędów ValueError (gdy
dane nie są liczbami) i ZeroDivisionError . Dodaj blok else do wyświetlania wyniku i
finally z komunikatem "Kolejna operacja..."
"""

while True:
    try:

        a = float(input("Podaj pierwszą cyfrę: "))
        b = float(input("Podaj drugą cyfrę: "))
        operacja = input("Podaj operację którą chcesz wykonać (+,-,*,/): ")

        if operacja == "+":
            wynik = a + b
        elif operacja == "-":
            wynik = a - b
        elif operacja == "*":
            wynik = a * b
        elif operacja == "/":
            wynik = a / b
        else:
            print("Nieznana operacja!")

        print("Wynik: ", wynik)

    except ValueError:
        print("Błąd: podano nieprawidłowe dane. Upewnij się, że wpisujesz liczby.")
    except ZeroDivisionError:
        print("Błąd: nie można dzielić przez zero!")
    finally:
        print("Kolejna operacja...")
