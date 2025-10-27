
def calculate_final_price(initial_price, discount):
    return initial_price - (initial_price * discount)

initial_price = float(input("Podaj cenę początkową: "))
discount = (float(input("Podaj wysokość rabatu w procentach: "))) /100

result = calculate_final_price(initial_price, discount)
print(f"Cena po rabacie wynosi: {result} PLN")

