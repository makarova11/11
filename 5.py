def average():
    number = map(int, input().split())
    numbers = []
    for i in number:
        numbers.append(i)
    average = sum(numbers)/len(numbers)
    return average
print(average())