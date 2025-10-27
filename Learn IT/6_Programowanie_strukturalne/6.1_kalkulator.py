
"""
Napisz funkcję kalkulator(a, b, operacja) , która przyjmuje dwie liczby i
string z operacją ( "+" , "-" , "*" lub / "). Funkcja powinna zwracać wynik
odpowiedniego działania
"""

def kalkulator(a, b, operacja):
    if operacja == "+":
        return a + b
    elif operacja == "-":
        return a - b
    elif operacja == "*":
        return a * b
    elif operacja == "/":
        if b != 0:
            return a / b
        else:
            return "Błąd: dzielenie przez zero!"
    else:
        return "Nieznana operacja!"
    

print("Prosty kalkulator")
a = float(input("Podaj pierwszą cyfrę: "))
b = float(input("Podaj drugą cyfrę: "))
operacja = input("Podaj operację (+, -, *, /): ")

wynik = kalkulator(a, b, operacja)
print(f"Wynik: {wynik}")
