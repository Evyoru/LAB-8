# Завдання 724: перемішування введеної послідовності слів

import random

# Введення слів в одному рядку
words = input("Enter the words: ").split()

# Перемішуємо слова у випадковому порядку
random.shuffle(words)

# Виведення результату
print(*words)