
"""
Stwórz słownik Pythona z ustawieniami aplikacji, np.
konfiguracja = {"uzytkownik": "admin", "motyw": "ciemny", "rozdzielczosc":
[1920, 1080]} . Zapisz ten słownik do pliku config.json z wcięciami i poprawnym
kodowaniem polskich znaków

import json
# Dane w Pythonie (słownik)
uzytkownik = {
"imie": "Zofia",
"wiek": 28,
"miasta": ["Gdańsk", "Warszawa"],
"aktywny": True
}
# --- Serializacja (Python -> JSON) ---
# Zapis do pliku
with open("uzytkownik.json", "w", encoding="utf-8") as f:
# indent - tworzy ładne wcięcia
# ensure_ascii=False - kluczowe dla polskich znaków!
json.dump(uzytkownik, f, indent=4, ensure_ascii=False)
# --- Deserializacja (JSON -> Python) ---
# Odczyt z pliku

with open("uzytkownik.json", "r", encoding="utf-8") as f:
dane_z_pliku = json.load(f)
print(dane_z_pliku["imie"]) # Zofia
"""
import json

konfiguracja = {
    "uzytkownik" : "admin", 
    "motyw" : "ciemny", 
    "rozdzielczosc" : [1920, 1080]
}

with open("config.json", "w", encoding="utf-8") as plik:
    json.dump(konfiguracja, plik, indent=4, ensure_ascii=False)

    print("Plik zapisany")

with open("config.json", "r", encoding="utf-8") as plik:
    caly_tekst = plik.read()

print(caly_tekst)