# Завдання 726: підрахунок кількості кожного символу у файлі без урахування регістру

from collections import Counter
from pprint import pprint

input_file = "data/input_726_1.txt"

# Зчитуємо весь вміст файлу
f = open(input_file, "r", encoding="utf-8")
text = f.read()
f.close()

# Переводимо літери в малі, щоб не враховувати регістр
text = text.lower()

# Рахуємо кількість кожного символу та гарно друкуємо результат
counts = Counter(text)
pprint(counts)