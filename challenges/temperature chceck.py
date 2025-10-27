
raining = True
haveUmbrella = True
temperature = 9

if temperature >= 40 or temperature <= 0:
    print("zostań w domu!")
elif temperature > 0 and temperature < 10 and haveUmbrella and raining:
    print("Możesz wyjść z parasolką")
elif raining == False and temperature >= 10:
    print("możesz wyjść bez parasolki")
else:
    print("zostań w domuu")
