
"""
Utwórz trzy zmienne ( a , b , c ) z tą samą wartością 256 . Sprawdź
i wyświetl ich id() . Następnie utwórz trzy zmienne z wartością 257 i również sprawdź ich
id() . Czy widzisz różnicę w zachowaniu Pythona? Wyjaśnij dlaczego w komentarzu.
"""

a = 256
b = 256
c = 256

print("ID dla wartości 256:")
print(id(a), id(b), id(c))

x = 257
y = 257
z = 257

print("ID dla wartości 257:")
print(id(x), id(y), id(z))