
print("konwerter psich lat na ludzkie")

dogAge = float(input("Podaj wiek psa (w latach):"))

humanAge = 0

if dogAge < 0:
    print("Błędna wartość")
elif dogAge <= 0:
    humanAge = dogAge * 15
elif dogAge <= 2:
    humanAge = 15 + (dogAge - 1) * 9
else:
    humanAge = 24 + (dogAge - 2) * 5

print("Wiek psa w ludzkich latach: ", humanAge)
