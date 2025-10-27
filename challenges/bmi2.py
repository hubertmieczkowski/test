
def calculateBMI(weight, height):
    return weight / ((height / 100) ** 2)

def clasyfiBMI(bmi):
    if bmi < 18.5:
        print("Masz niedowagę!")
    elif bmi < 25:
        print("Waga jest ok")
    elif bmi < 30:
        print("Waga jest trochę za duża")
    else:
        print("Idź pobiegaj czy coś")

weight = float(input("Podaj sowją wagę w kg: "))
height = float(input("Podaj swój wzrost w cm: "))

bmi = calculateBMI(weight, height)
print(f"Twoje BMI wynosi: {bmi}")

clasyfi = clasyfiBMI(bmi)
