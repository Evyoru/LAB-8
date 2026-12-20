# Завдання 755: читання перших n рядків файлу

def read_first_lines(filename, n):
    f = open(filename, "r", encoding="utf-8")

    # Зчитуємо всі рядки файлу у список
    lines = f.readlines()
    f.close()

    # Беремо лише перші n рядків
    return lines[:n]


# Введення n та виклик функції
input_file = "data/input_755_1.txt"
count = int(input("Enter n: "))
lines = read_first_lines(input_file, count)
print(lines)