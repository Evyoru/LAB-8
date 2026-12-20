# Завдання 757: виведення останніх n рядків файлу

# Введення n
input_file = "data/input_757_1.txt"
count = int(input("Enter n: "))

# Зчитуємо всі рядки файлу у список
f = open(input_file, "r", encoding="utf-8")
lines = f.readlines()
f.close()

# Визначаємо, з якого рядка починати виведення
start = len(lines) - count

# Якщо n більше за кількість рядків - виводимо весь файл
if start < 0:
    start = 0

# Виводимо останні n рядків без зайвого символу переносу
for line in lines[start:]:
    print(line.rstrip("\n"))