
setData = {1,2,3,4,5,6}

print(type(setData))
print(setData)
setData.discard(1)
print(setData)
for value in setData:
    print(value)

frozenData = frozenset(setData)

frozenData.add(11)
print(frozenData)