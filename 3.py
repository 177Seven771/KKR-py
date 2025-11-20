print("\n--- Завдання 3: Автолюбителі ---")

filename_all = "autolovers.txt"
filename_filtered = "bmw_white.txt"

# файл з даними
cars_list = [
    "Петренко,BMW,AA1111AA,білий",
    "Іваненко,Audi,BB2222BB,чорний",
    "Сидоренко,BMW,CC3333CC,червоний",
    "Коваленко,Toyota,DD4444DD,білий",
    "Бондар,BMW,EE5555EE,білий",
    "Ткач,BMW,FF6666FF,білий",
    "Шевченко,Mercedes,GG7777GG,сірий",
    "Мельник,BMW,HH8888HH,синій",
    "Бойко,Lexus,II9999II,білий",
    "Кравчук,Nissan,JJ0000JJ,зелений"
]

with open(filename_all, "w", encoding="utf-8") as f:
    for car in cars_list:
        f.write(car + "\n")

print(f"Створено файл '{filename_all}' з тестовими даними.")

# 2. фільтрація данних
count_found = 0
try:
    with open(filename_all, "r", encoding="utf-8") as file_in, \
         open(filename_filtered, "w", encoding="utf-8") as file_out:
        
        for line in file_in:
            # Видаляємо зайві пробіли і розбиваємо рядок по комі
            parts = line.strip().split(',')
            
            if len(parts) == 4:
                surname = parts[0].strip()
                brand = parts[1].strip()
                number = parts[2].strip()
                color = parts[3].strip()
                
                # Умова BMW і колір білий
                if brand == "BMW" and color == "білий":
                    file_out.write(line)
                    count_found += 1

    print(f"Обробку завершено. Знайдено авто: {count_found}.")
    print(f"Результат записано у файл '{filename_filtered}'.")

except FileNotFoundError:
    print("Файл не знайдено.")