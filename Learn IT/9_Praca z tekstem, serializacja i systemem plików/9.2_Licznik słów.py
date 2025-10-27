
"""
Stwórz program, który pyta o nazwę pliku, odczytuje go, a następnie zlicza i
wyświetla całkowitą liczbę słów w tym pliku. Obsłuż błąd FileNotFoundError , jeśli plik nie
istnieje

with open("dane.txt", "r", encoding="utf-8") as f:
# 1. Odczyt całego pliku na raz (dla małych plików)
caly_tekst = f.read()
# 2. Odczyt linia po linii (najlepsze dla dużych plików)
f.seek(0) # Wracamy na początek pliku
for linia in f:
print(linia.strip()) # .strip() usuwa białe znaki, w tym '\n'
# 3. Odczyt wszystkich linii do listy
f.seek(0)
wszystkie_linie = f.readlines()
"""
try:
    with open("dziennik.txt", "r", encoding="utf-8") as f:
        full_text = f.read()
        words = full_text.split()
        words_len = len(words)

        print(f"Liczba słów w pliku: {words_len}")
except FileNotFoundError:
    print("File not found!")