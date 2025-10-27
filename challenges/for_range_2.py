
n = int(input("Podaj liczbę: "))
even = []
odd = []

for number in range(1, n + 1):
    if number % 2 == 0:
        even.append(number)
    else:
        odd.append(number)
print("liczby parzyste: ", even, "Liczby nieparzyste: ", odd)

