
def find_largest(num1, num2):
    if num1 > num2:
        print("num1 jest większe od ", num2)
    elif num1 < num2:
        print("num2 jest większe od ", num1)
    else:
        print("obie cyfry są równe")

num1 = float(input("Podaj 1 cyfrę: "))
num2 = float(input("Podaj 2 cyfrę: "))

result = find_largest(num1, num2)
print(result)
