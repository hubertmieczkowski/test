
n = int(input("Podaj liczbę: "))
list = []

for a in range(1, n + 1):
    a = a ** 2
    list.append(a)
    print(a)

if list:
    print(list)
else:
    print("lista jest pusta")