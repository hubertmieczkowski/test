
"""
Mając listę słów slowa = ["jabłko", "banan", "kiwi", "gruszka",
"truskawka"] , użyj list comprehension, aby stworzyć nową listę zawierającą tylko te
słowa, które mają więcej niż 5 liter
"""
slowa = ["jabłko", "banan", "Kiwi", "gruszka", "truskawka"]

new_list = [x for x in slowa if len(x) > 5]
print(new_list)