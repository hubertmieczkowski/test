
"""
 Użyj funkcji map() , aby przekształcić listę imion imiona =
["anna", "piotr", "kasia"] w listę imion pisanych wielką literą
"""

imiona = ["anna", "piotr", "kasia"]

imiona_wielka = list(map(str.capitalize, imiona))
print(imiona_wielka)