def sort():
    lines = []
    while True:
        line = input()
        if line == '':
            break
        else:
            lines.append(line)

    text = ' '.join(lines)

    signs = ".,!?;:()[]{}'\"-"
    for symbol in text:
        if symbol in signs:
            text = text.replace(symbol, ' ')

    text = text.lower()
    words = text.split()

    freq = {}
    order = []

    for word in words:
        if word not in freq:
            freq[word] = 0
            order.append(word)
        freq[word] += 1
    items = []
    i = 0
    for word in order:
        items.append((-freq[word], i, word))
        i = i + 1

    items.sort()

    for item in items:
        print(item[2])

print(sort())