
"""
Stwórz domknięcie (closure). Napisz funkcję stworz_licznik() , która
zwraca funkcję. Każde wywołanie zwróconej funkcji powinno zwiększać wewnętrzny licznik i
zwracać jego aktualną wartość
"""

def stworz_licznik():
    """
    Tworzy domknięcie (closure), które przechowuje wewnętrzny licznik.
    Każde wywołanie zwróconej funkcji zwiększa licznik o 1
    i zwraca jego aktualną wartość.

    Zwraca:
    --------
    function
        Funkcję, która po każdym wywołaniu zwraca zwiększoną wartość licznika.
    """
    licznik = 0  # zmienna zewnętrzna (będzie "zapamiętana" w closure)

    def zwieksz():
        nonlocal licznik  # pozwala modyfikować zmienną z zewnętrznego zakresu
        licznik += 1
        return licznik

    return zwieksz

licznik1 = stworz_licznik()
print(licznik1())  
print(licznik1())  
print(licznik1())

licznik2 = stworz_licznik()
print(licznik2())