"""
Napisz program, który odczytuje plik produkty.csv i oblicza sumę cen
wszystkich produktów. Użyj csv.DictReader , aby łatwiej odwoływać się do kolumn po
nazwach
"""

import csv

suma_cen = 0.0


with open("produkty.csv", "r", encoding="utf-8") as plik:
    reader = csv.DictReader(plik)

    for wiersz in reader:
            
        suma_cen += float(wiersz["cena"])

print(f"Łączna suma cen wszystkich produktów: {suma_cen:.2f} PLN")