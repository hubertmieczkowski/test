"""
Użyj modułu pathlib , aby napisać skrypt, który tworzy
strukturę folderów: Projekt/src , Projekt/data , Projekt/docs
"""

from pathlib import Path

sciezka_glowna = Path("Projekt")

podfoldery = ["src", "data", "docs"]

for nazwa in podfoldery:
    folder = sciezka_glowna / nazwa
    folder.mkdir(parents=True, exist_ok=True)
    print(f"Utworzono folder: {folder}")

print("Struktura folderów została utworzona pomyślnie!")