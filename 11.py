def change():
    line1 = input()
    parts = line1.split()
    numbers = []
    for part in parts:
        numbers.append(int(part))
    command = input()
    direction = command[0]
    k = int(command[1:])
    n = len(numbers)
    k = k % n

    if direction == 'R':
        result = numbers[-k:] + numbers[:-k]
    else:  # direction == 'L'
        result = numbers[k:] + numbers[:k]

    for i in range(len(result)):
        if i > 0:
            print(' ', end='')
        print(result[i], end='')
    print()
change()
