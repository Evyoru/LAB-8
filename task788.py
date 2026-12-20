# Завдання 788: випадкове слово зі словника SOWPODS

import random


def get_random_word(filename):
    f = open(filename, "r", encoding="utf-8")

    # Зчитуємо слова зі словника (одне слово в кожному рядку)
    words = f.read().split()
    f.close()

    # Обираємо випадкове слово
    return random.choice(words)


# Виклик функції
print(get_random_word("data/sowpods.txt"))