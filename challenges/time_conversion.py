def konwertuj_czas(liczba: float, jednostka_wej: str, jednostka_wyj: str) -> float:
 
   
    if jednostka_wej == "godziny":
        sekundy = liczba * 3600
    elif jednostka_wej == "minuty":
        sekundy = liczba * 60
    elif jednostka_wej == "sekundy":
        sekundy = liczba
    else:
        raise ValueError("Nieznana jednostka wejściowa!")

    
    if jednostka_wyj == "godziny":
        return sekundy / 3600
    elif jednostka_wyj == "minuty":
        return sekundy / 60
    elif jednostka_wyj == "sekundy":
        return sekundy
    else:
        raise ValueError("Nieznana jednostka wyjściowa!")


# --- Główna część programu ---
if __name__ == "__main__":
    print("=== KONWERTER JEDNOSTEK CZASU ⏱️ ===")

    while True:
        print("""
Wybierz konwersję:
1. Godziny → Minuty
2. Godziny → Sekundy
3. Minuty → Godziny
4. Minuty → Sekundy
5. Sekundy → Minuty
6. Sekundy → Godziny
""")

        try:
            opcja = int(input("Podaj numer konwersji (1–6): "))
            liczba = float(input("Podaj wartość czasu do przeliczenia: "))

            if opcja == 1:
                jednostka_wej, jednostka_wyj = "godziny", "minuty"
            elif opcja == 2:
                jednostka_wej, jednostka_wyj = "godziny", "sekundy"
            elif opcja == 3:
                jednostka_wej, jednostka_wyj = "minuty", "godziny"
            elif opcja == 4:
                jednostka_wej, jednostka_wyj = "minuty", "sekundy"
            elif opcja == 5:
                jednostka_wej, jednostka_wyj = "sekundy", "minuty"
            elif opcja == 6:
                jednostka_wej, jednostka_wyj = "sekundy", "godziny"
            else:
                print(" Nieprawidłowy numer opcji! Spróbuj ponownie.")
                continue

            wynik = konwertuj_czas(liczba, jednostka_wej, jednostka_wyj)
            print(f"\n {liczba} {jednostka_wej} = {wynik:.2f} {jednostka_wyj}")

        except ValueError as e:
            print(f"\n Błąd: {e}")

        # Zapytanie użytkownika, czy chce kontynuować
        dalej = input("\nCzy chcesz wykonać kolejną konwersję? (t/n): ").lower()
        if dalej != "t":
            print("\nDziękujemy za skorzystanie z konwertera! ")
            break