import math
print("Первая окружность:")
x1 = float(input("X центра: "))
y1 = float(input("Y центра: "))
r1 = float(input("Радиус: "))
print("Вторая окружность:")
x2 = float(input("X центра: "))
y2 = float(input("Y центра: "))
r2 = float(input("Радиус: "))
distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
if distance > r1 + r2:
    print("Окружности лежат одна вне другой, не касаясь.")
elif distance == r1 + r2:
    print("Окружности имеют внешнее касание.")
elif distance < r1 + r2 and distance > abs(r1 - r2):
    print("Окружности пересекаются.")
elif distance == abs(r1 - r2):
    print("Окружности имеют внутреннее касание.")
else:  # distance < abs(r1 - r2)
    print("Одна окружность лежит внутри другой, не касаясь.")