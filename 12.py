def count_letters():
    text = input()
    words = text.split()
    letters_holles = "abdegopq"
    total_holes = 0
    total_no_holes = 0
    result = []

    for word in words:
        holes_in_word = 0
        for char in word:
            if char in letters_holles:
                holes_in_word += 1
        total_holes += holes_in_word
        total_no_holes += len(word) - holes_in_word

        if holes_in_word >= 2:
            result.append(word)

    print(total_holes)
    print(total_no_holes)
    print(result)

count_letters()