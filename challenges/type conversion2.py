
list = [7,8,9,10,11,12]
print(list)
tupleNumbers = tuple(list)
print(tupleNumbers)

mixedList = ["Hubert", 66, 66.666]
print(mixedList)

setMixed = set(mixedList)
print(setMixed, type(setMixed))

frozenSetNumbers = frozenset(tupleNumbers)
print(frozenSetNumbers, type(frozenSetNumbers))

nameAgePairs = (("Marek", 45), ("Hubert", 34), ("Marta", 32), ("Olek",0))
print(nameAgePairs)

dictPairs = dict(nameAgePairs)
for values in dictPairs:
    print(values + " ma " + str(dictPairs[values]) + " lat" )
