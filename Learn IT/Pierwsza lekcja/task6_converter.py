
# Konwersja z systemu dziesiętnego na inne
#liczba_dziesietna = 255
#print(bin(liczba_dziesietna)) # '0b11111111'
#print(hex(liczba_dziesietna)) # '0xff'
#print(oct(liczba_dziesietna)) # '0o377'
# Konwersja z innych systemów na dziesiętny
#lancuch_binarny = "1010"
#wynik_dziesietny = int(lancuch_binarny, 2)
#print(wynik_dziesietny) # 10

intNumber = int(input("Podaj liczbę całkowitą: "))
print("Twoja liczba w systemie dwójkowym: ", bin(intNumber))
print("Twoja liczba w systemie szesnastkowym: ", hex(intNumber))