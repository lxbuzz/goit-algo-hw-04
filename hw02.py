# * `hw02.py` — Скрипт для читання даних про котів та перетворення їх у список словників.
# * `cats_hw02.csv` — Файл з даними про котів у форматі CSV.

def get_cats_info(path):
    cats_list = []
    
    try:
        # Відкриваємо файл з вказанням кодування
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                # Видаляємо пробіли та символи переносу рядка
                line = line.strip()
                if not line:
                    continue
                
                try:
                    # Розділяємо рядок на частини
                    cat_id, name, age = line.split(',')
                    
                    # Створюємо словник для поточного кота
                    cat_dict = {
                        "id": cat_id,
                        "name": name,
                        "age": age
                    }
                    
                    # Додаємо словник до загального списку
                    cats_list.append(cat_dict)
                    
                except ValueError:
                    print(f"Помилка: Рядок має неправильний формат: '{line}'")
                    continue
                    
        return cats_list

    except FileNotFoundError:
        print(f"Помилка: Файл за шляхом '{path}' не знайдено.")
        return []
    except Exception as e:
        print(f"Сталася помилка при читанні файлу: {e}")
        return []

# Приклад використання:
# cats_info = get_cats_info("cats_hw02.csv")
# print(cats_info)