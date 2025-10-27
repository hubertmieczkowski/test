

def calculate_human_age(dog_age):
    if dog_age <= 2:
        return dog_age * 10.5
    else:
        return 21 + (dog_age - 2) * 4
    
while True:
    dog_age = float(input("Podaj wiek psa w latach: "))
    human_years = calculate_human_age(dog_age)
    print(f"Wiek Twojego psa w ludzkich latach wynosi: {human_years}")
    
    end = input("Chcesz kontynuować? t/n: ")
    if end.lower() == "n":
        print("Dzięki, nara!")
        break
    
    


   

