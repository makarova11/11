def sort_string():
    line = input()
    chars = list(line)
    chars.sort()
    sorted_line = ''.join(chars)
    return sorted_line

print(sort_string())