
"""
Napisz program, który w pętli prosi użytkownika o wpisanie jednej
linii tekstu. Każda wpisana linia powinna być dopisywana (tryb 'a' ) do pliku
dziennik.txt . Program kończy działanie, gdy użytkownik wpisze "koniec"

dane_do_zapisu = ["Pierwsza linia\n", "Druga linia\n"]
with open("nowy_plik.txt", "w", encoding="utf-8") as f:
f.write("To jest pojedyncza linia.\n")
f.writelines(dane_do_zapisu) # Zapisuje listę stringów
"""

while True:
    end = input("Czy chcesz zakończyć program? T/N: ")
    if end.upper() == "T":
        print("Dzięki, nara!")
        break
    txt_line = input("Wpisz tekst: ")
    with open("dziennik.txt", "a", encoding="utf-8") as file:
        file.write(txt_line + "\n")