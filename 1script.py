import os
from datetime import datetime

file_path = r"C:/Users/Home/Desktop/my_projects/diary.txt"  # Укажи свой путь

# Читаем предыдущие записи
if os.path.exists(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    print("=== ПРЕДЫДУЩИЕ ЗАПИСИ ===\n")
    print(content if content.strip() else "(записей пока нет)")
else:
    print("Файл дневника не найден. Будет создан новый.")
    content = ""

# Запрашиваем новую запись
print("\n=== НОВАЯ ЗАПИСЬ ===")
new_entry = input("Введите текст: ")

# Добавляем дату и время
now = datetime.now()
date_str = now.strftime("%Y-%m-%d %H:%M:%S")

# Сохраняем в файл
with open(file_path, "a", encoding="utf-8") as f:
    f.write(f"{date_str} | {new_entry}\n")

print("\nГотово! Запись сохранена.")