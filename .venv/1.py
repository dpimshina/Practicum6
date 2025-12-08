a, b = map(float,input("Введите размер ковровой дорожк: ").split('x'))
r = 6.5
import math
dm = 2 * r
dg = math.sqrt(a ** 2 + b ** 2)
if dg <= dm:
    print("Да")
else:
    print("Нет")