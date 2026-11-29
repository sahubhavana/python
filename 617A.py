x = int(input())

count = 0

while x > 0:
    if x >= 5:
        x = x - 5
    elif x >= 4:
        x = x - 4
    elif x >= 3:
        x = x - 3
    elif x >= 2:
        x = x - 2
    else:
        x = x - 1

    count += 1

print(count)
