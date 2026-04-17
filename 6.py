def divisors():
    number = int(input())
    divisor = []
    for i in range(1, number + 1):
        if number % i == 0:
            divisor.append(i)
    return divisor

print(divisors())

