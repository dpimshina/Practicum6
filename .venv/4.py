coord = input()
letter = coord[0]
number = int(coord[1])
x = ord(letter) - ord('a') + 1
if (x + number) % 2 == 0:
    print("черный")
else:
    print("белый")