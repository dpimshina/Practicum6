x1, y1 = map(float, input("1-й прямоугольник (верхний левый угол x y): ").split())
x2, y2 = map(float, input("1-й прямоугольник (нижний правый угол x y): ").split())
x3, y3 = map(float, input("2-й прямоугольник (верхний левый угол x y): ").split())
x4, y4 = map(float, input("2-й прямоугольник (нижний правый угол x y): ").split())
if x1 >= x2 or y1 <= y2 or x3 >= x4 or y3 <= y4:
    print("Ошибка ввода: некорректные координаты")
    exit()
if max(x1, x3) < min(x2, x4) and max(y2, y4) < min(y1, y3):
    print("Прямоугольники имеют пересечение")
else:
    if (max(x1, x3) == min(x2, x4) or max(y2, y4) == min(y1, y3)):
        print("Прямоугольники имеют касание")
    else:
        if x1 >= x3 and x2 <= x4 and y1 <= y3 and y2 >= y4:
            print("Первый прямоугольник внутри второго")
        elif x3 >= x1 and x4 <= x2 and y3 <= y1 and y4 >= y2:
            print("Второй прямоугольник внутри первого")
        else:
            print("Прямоугольники лежат вне друг друга, не касаясь")