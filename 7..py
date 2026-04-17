def number():
    numbers = list(map(int, input().split()))
    even = []
    noeven = []
    for j in numbers:
            if j % 2 == 0:
                even.append(j)
            else:
                noeven.append(j)
    evens = sum(even)
    noevens = sum(noeven)
    return evens, noevens
print(number())