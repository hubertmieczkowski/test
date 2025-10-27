
"""
Napisz program, który używając zagnieżdżonych pętli for (jedna w
drugiej), wyświetli tabliczkę mnożenia od 1 do 5. (Wskazówka: for i in range(1, 6):
for j in range(1, 6): ... )
"""

for number1 in range(1,6):
    for number2 in range(1,6):
        print(f"{number1} * {number2} = {number1 * number2}")