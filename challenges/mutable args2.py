
def analize_temp(temperatures):
    avgTemp = sum(temperatures) / len(temperatures)
    minTemp = min(temperatures)
    maxTemp = max(temperatures)

    return(avgTemp, minTemp, maxTemp)

temperatures = []

while True:
    temp = input("Podaj temp w C lub zakoncz:")
    if temp == "koniec":
        break
    else:
        temperatures.append(float(temp))

data = analize_temp(temperatures)
avg = data[0]
min = data[1]
max = data[2]

print(f"avg: {avg}, min: {min}, max: {max}")