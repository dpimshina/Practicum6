n = int(input("Введите номер позиции (начиная с 1): "))
position = 0
current_num = 0
while True:
    if current_num == 0:
        num_digits = 1
    else:
        temp = current_num
        num_digits = 0
        while temp > 0:
            num_digits += 1
            temp //= 10
    if position + num_digits >= n:
        digit_pos = n - position - 1
        temp = current_num
        for i in range(num_digits - digit_pos - 1):
            temp //= 10
        result = temp % 10
        print("Цифра на позиции", n, "=", result)
        break
    position += num_digits
    current_num += 1