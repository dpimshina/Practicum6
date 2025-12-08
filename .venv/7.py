K = int(input("Сколько штук суши нужно заказать? "))
found = False
for x in range(K // 5 + 1):
    remaining = K - 5 * x
    if remaining >= 0 and remaining % 7 == 0:
        found = True
        break
if found:
    print("Можно заказать")
else:
    print("Нельзя заказать")