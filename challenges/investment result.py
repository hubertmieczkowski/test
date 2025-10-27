
capital = 5000
rateOfInterest = 0.08
inflationRate = 0.15



earnedMoney = capital * rateOfInterest
print("Zarobione pieniądze: ", earnedMoney)


lostMoney = capital * inflationRate
print("Spadek wartości kapitału o: ", lostMoney)


newCapital = capital + earnedMoney - lostMoney
print("Wartość kapitału po roku: ", newCapital)