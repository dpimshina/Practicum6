n, m = map(float,input("Введите размер оцепленного района: ").split('x'))
k = int(input("Введите колличсетво кварталов: "))
if (k % n == 0 and k // n <= m) or (k % m == 0 and k // m <= n):
    print("успешно")
else:
    print("неосуществимо")