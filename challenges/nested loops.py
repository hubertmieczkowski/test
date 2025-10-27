
nested_list = [
    [1, 2, 3],
    ["a", "b", "c"],
    [True, False, None]
]

for sublist in nested_list:
    for v in sublist:
        print(v)