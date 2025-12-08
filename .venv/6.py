N = int(input("Сколько малышей в группе? "))
K = int(input("Вместимость карусели (детей)? "))
M = int(input("Длительность одного сеанса (минут)? "))
total_rides = N * 2
if total_rides % K == 0:
    sessions = total_rides // K
else:
    sessions = total_rides // K + 1
total_time = sessions * M
print("Минимальное время для завершения мероприятия:", total_time, "минут")