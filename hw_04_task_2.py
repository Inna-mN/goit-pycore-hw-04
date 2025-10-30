def get_cats_info(path):
    cats = []
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:  # пропускаємо порожні рядки
                    continue

                try:
                    cat_id, name, age = line.split(",")
                    cat_dict = {
                        "id": cat_id,
                        "name": name,
                        "age": age
                    }
                    cats.append(cat_dict)
                except ValueError:
                    print(f"Помилка при обробці рядка: '{line}'. Пропускаємо.")
                    continue

        return cats

    except FileNotFoundError:
        print(f"Файл '{path}' не знайдено.")
        return []
    except Exception as e:
        print(f"Сталася помилка: {e}")
        return []

cats_info = get_cats_info("cats_file.txt")
print(cats_info)

# Файлу не існує 
cats_info = get_cats_info("file_not_found.txt")
print(cats_info)
