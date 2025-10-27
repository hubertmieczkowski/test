
"""
Rozbuduj funkcję do walidacji hasła. Powinna ona zwracać listę
wszystkich błędów walidacji, zamiast rzucać wyjątkiem po pierwszym napotkanym
problemie. Jeśli lista błędów nie jest pusta, rzuć własnym wyjątkiem BladWalidacjiError ,
przekazując do niego tę listę
"""

class BladWalidacjiError(Exception):
    def __init__(self, lista_bledow):
        self.lista_bledow = lista_bledow

    def __str__(self):
        return f"Błąd walidacji hasła:\n- " + "\n- ".join(self.lista_bledow)


# Funkcja walidująca hasło
def waliduj_haslo(haslo):
    bledy = []

    # Długość
    if len(haslo) < 8:
        bledy.append("Hasło musi mieć co najmniej 8 znaków.")

    # Przynajmniej jedna wielka litera
    if not any(ch.isupper() for ch in haslo):
        bledy.append("Hasło musi zawierać co najmniej jedną wielką literę.")

    # Przynajmniej jedna mała litera
    if not any(ch.islower() for ch in haslo):
        bledy.append("Hasło musi zawierać co najmniej jedną małą literę.")

    # Przynajmniej jedna cyfra
    if not any(ch.isdigit() for ch in haslo):
        bledy.append("Hasło musi zawierać co najmniej jedną cyfrę.")

    # Przynajmniej jeden znak specjalny
    znaki_specjalne = "!@#$%^&*()_+-=[]{}|;:,.<>/?"
    if not any(ch in znaki_specjalne for ch in haslo):
        bledy.append("Hasło musi zawierać co najmniej jeden znak specjalny.")


    if bledy:
        raise BladWalidacjiError(bledy)

   
    return True


try:
    haslo = input("Podaj hasło do sprawdzenia: ")
    if waliduj_haslo(haslo):
        print("Hasło jest poprawne ")

except BladWalidacjiError as e:
    print(e)