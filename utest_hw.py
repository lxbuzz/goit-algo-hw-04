import os
from hw01 import total_salary
from hw02 import get_cats_info

def create_test_files():
    # Створення файлу для Завдання 1
    with open("salary_test.txt", "w", encoding="utf-8") as f:
        f.write("Alex Korp,3000\nNikita Borisenko,2000\nSitarama Raju,1000")
    
    # Створення файлу для Завдання 2
    with open("cats_test.txt", "w", encoding="utf-8") as f:
        f.write("60b90c1c13067a15887e1ae1,Tayson,3\n60b90c2413067a15887e1ae2,Vika,1")

def test_homework():
    print("--- Перевірка Завдання 1 (Salary) ---")
    total, average = total_salary("salary_test.txt")
    print(f"Загальна: {total}, Середня: {average}")
    assert total == 6000, "Помилка у розрахунку загальної суми"
    assert average == 2000, "Помилка у розрахунку середньої суми"
    print("✅ Завдання 1 пройдено успішно!\n")

    print("--- Перевірка Завдання 2 (Cats) ---")
    cats = get_cats_info("cats_test.txt")
    print(f"Отримано котів: {len(cats)}")
    assert len(cats) == 2, "Має бути 2 коти"
    assert cats[0]["name"] == "Tayson", "Помилка у зчитуванні імені"
    print("✅ Завдання 2 пройдено успішно!\n")

    # Очищення після тесту
    os.remove("salary_test.txt")
    os.remove("cats_test.txt")

if __name__ == "__main__":
    try:
        create_test_files()
        test_homework()
        print("Всі тести пройдено успішно!")
    except Exception as e:
        print(f"❌ Тест не пройдено: {e}")