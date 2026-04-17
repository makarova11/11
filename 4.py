def removal_of_signs():
    offer = input()
    symbols = "!,.-_?^$_()\'"
    for s in symbols:
        offer = offer.replace(s, "")

    words = offer.split()
    unique_words = list(set(words))
    return unique_words
print(removal_of_signs())
