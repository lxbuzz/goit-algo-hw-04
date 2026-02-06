# * `hw01.py` — Скрипт для аналізу файлу із зарплатами та розрахунку загальної/середньої суми.
# * `salary_hw01 .csv` — Файл з даними щодо зарплат у форматі CSV.

def total_salary(path):
    total = 0
    count = 0
    
    try:
        # Відкриваємо файл за допомогою контекстного менеджера, кодування utf-8 

        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                # Очищаємо рядок від зайвих символів та розділяємо його на ім'я та зарплату

                stripped_line = line.strip()
                if not stripped_line: # Пропускаємо порожні рядки
                    continue
                
                try:
                    name, salary = stripped_line.split(',')
                    total += float(salary)
                    count += 1
                except ValueError:
                    print(f"Попередження: Некоректні дані у рядку: {line}")
        
        # Перевіряємо, чи були дані, щоб уникнути ділення на нуль
        if count == 0:
            return 0, 0
        
        average = total / count
        return total, average

    except FileNotFoundError:
        print(f"Помилка: Файл за шляхом '{path}' не знайдено.")
        return 0, 0
    except Exception as e:
        print(f"Сталася непередбачена помилка: {e}")
        return 0, 0

# Приклад використання:
# total, average = total_salary("salary_hw01.csv")
# print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
