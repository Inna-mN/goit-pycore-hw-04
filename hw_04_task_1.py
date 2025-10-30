def total_salary(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            total = 0
            count = 0

            for line in file:
                line = line.strip()
                if not line:  # пропускаємо порожні рядки
                    continue
                try:
                    name, salary = line.split(",")
                    total += int(salary)
                    count += 1
                except ValueError:
                    print(f"Помилка в рядку: '{line}'. Пропускаємо.")
                    continue

        if count == 0:
            return (0, 0)

        average = total / count
        return (total, average)

    except FileNotFoundError:
        print(f"Файл '{path}' не знайдено.")
        return (0, 0)
    except Exception as e:
        print(f"Сталася помилка: {e}")
        return (0, 0)

total, average = total_salary("salary_file.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")

# Файлу не існує
total, average = total_salary("file_not_found.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")