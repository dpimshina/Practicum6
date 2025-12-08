n = int(input("Введите номер позиции (начиная с 1): "))
sequence = ""
current_num = 0
while len(sequence) < n:
    sequence += str(current_num)
    current_num += 1
print("Цифра на позиции", n, "=", sequence[n - 1])
