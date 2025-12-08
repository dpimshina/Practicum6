a, b = map(float,input("Отверстие в стене: ").split('x'))
c, d, e = map(float,input("Размер кирпичей: ").split('x'))
min, max = sorted([a, b])
if any(sorted([a, b]) <= [min, max] for a, b in [(c,d), (c,e), (d,e)]):
    print("Да")
else:
    print("Нет")