
text = "Hello"

print(dir(text))

print(text.upper())

x = 666
y = 666

print( x is y)

listOne = [9,8,7,6]
listTwo = listOne

print(listOne is listTwo)

listOne.append(5)
print(listOne)
if listOne is listTwo:
    print("Ociechujsatakesame")