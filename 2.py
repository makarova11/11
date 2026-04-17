def removal_three():
    number = map(int, input().split())
    numbers = []
    for i in number:
        numbers.append(i)
    numbers.remove(3)
    return numbers

print(removal_three())


