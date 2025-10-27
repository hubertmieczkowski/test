
def calculate_area(lenght, width):
    return lenght * width

lenght = float(input("Podaj długość prostokąta: "))
width = float(input("Podaj szerokość prostokąta: "))

surface = calculate_area(lenght, width)
print(surface)
