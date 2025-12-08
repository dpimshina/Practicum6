def knight_move(a, b):
    x1, y1 = ord(a[0])-97, int(a[1])-1
    x2, y2 = ord(b[0])-97, int(b[1])-1
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    return (dx == 1 and dy == 2) or (dx == 2 and dy == 1)
print(knight_move("a1", "b3"))
print(knight_move("a1", "c2"))