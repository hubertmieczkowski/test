"""
Masz listę słowników: produkty = [{"nazwa": "Mleko", "cena":
3.50}, {"nazwa": "Chleb", "cena": 4.20}] . Zapisz te dane do pliku produkty.csv ,
gdzie pierwszy wiersz to nagłówki ("nazwa", "cena")

import csv
dane_csv = [
["Imię", "Wiek", "Miasto"],
["Anna", 25, "Gdańsk"],
["Piotr", 32, "Kraków"]
]
# --- Zapis do pliku CSV ---
with open("dane.csv", "w", newline="", encoding="utf-8") as f:
writer = csv.writer(f, delimiter=';') # Możemy zmienić separator
writer.writerows(dane_csv)
# --- Odczyt z pliku CSV ---
with open("dane.csv", "r", encoding="utf-8") as f:
reader = csv.reader(f, delimiter=';')
for wiersz in reader:
print(wiersz)
"""
import csv

produkty = [{"nazwa" : "Mleko", "cena" : 3.50}, {"nazwa" : "Chleb", "cena" : 4.20}]

with open("produkty.csv", "w", newline="", encoding="utf-8") as plik:
    
    headers = ["nazwa", "cena"]
    writer = csv.DictWriter(plik, fieldnames=headers)

    writer.writeheader()

    writer.writerows(produkty)
    print("dane zapisane")