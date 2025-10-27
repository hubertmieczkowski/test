
"""
Program "myśli" o liczbie (np. sekret = 42 ).
Użyj pętli while True , aby w nieskończoność prosić użytkownika o podanie liczby.
Wewnątrz pętli, sprawdź, czy podana liczba jest równa sekretnej. Jeśli tak, wyświetl
gratulacje i użyj break , aby zakończyć grę. Jeśli nie, poinformuj, że to zła liczba
"""

import random
sekret = random.randint(1,100)
user_number = int(input("Zgadnij liczbę od 1 do 100: "))
print(sekret)

while True:
    if user_number == sekret:
        print("Gratulacje! Trafiłeś!")
        break  
    else:
        user_number = int(input("Niestety, spróbuj jeszcze raz: "))