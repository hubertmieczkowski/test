
def c_to_f(cel):
    return cel * 9 / 5 + 32

def f_to_c(farh):
    return (farh - 32) * 5 / 9

unit = input("C - F czy F - C: ")

if unit == "C":
    cel = float(input("Podaj celcjusze: "))
    result = c_to_f(cel)
    print(result)
else:
    farh = float(input("Podaj farenhajty: "))
    result = f_to_c(farh)
    print(result)