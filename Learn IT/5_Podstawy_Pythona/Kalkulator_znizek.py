
"""
Napisz program, który oblicza cenę biletu. Cena bazowa to 100 PLN.
Jeśli użytkownik jest studentem ( tak/nie ) LUB ma mniej niż 18 lat, przysługuje mu 50%
zniżki. Użyj operatorów or i and
"""

base_price = 100

age = int(input("Podaj swój wiek: "))
student = input("Czy jesteś studentem: ")

if student == "tak" or age < 18:
    final_price = base_price * 0.5
else:
    final_price = base_price

print(f"Cena biletu: {final_price} PLN")