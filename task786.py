# Завдання 786: прізвища учнів із середнім балом більше 6

input_file = "data/input_786_1.txt"
output_file = "data/output_786_1.txt"

# Відкриваємо вхідний файл для читання, а вихідний - для запису
f_in = open(input_file, "r", encoding="utf-8")
f_out = open(output_file, "w", encoding="utf-8")

# Перебираємо рядки з учнями: Прізвище Клас Оцінки
for line in f_in:
    parts = line.split()

    # Пропускаємо рядки без оцінок
    if len(parts) >= 3:
        # Оцінки починаються з третього елемента рядка
        marks = parts[2:]

        # Рахуємо суму оцінок та середній бал
        total = 0
        for mark in marks:
            total = total + int(mark)
        average = total / len(marks)

        # Записуємо прізвище, якщо середній бал більше 6
        if average > 6:
            f_out.write(parts[0] + "\n")

# Закриваємо файли
f_in.close()
f_out.close()