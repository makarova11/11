def summa():
    number = list(map(int, input().split()))
    if len(number) != 10:
        return []

    numbers = []
    for i in range(1, 9):
        numbers.append(number[i-1] + number[i+1])
    return numbers

print(summa())