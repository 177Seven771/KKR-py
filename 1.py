import math

print("--- Завдання 1: Табулювання функції ---")

# дані з перевіркою
while True:
    try:
        x_start = float(input("Введіть X поч: "))
        x_end = float(input("Введіть X кінц: "))
        dx = float(input("Введіть крок dx: "))
        
        if dx <= 0:
            print("Крок dx має бути додатним числом!")
            continue
        break
    except ValueError:
        print("Будь ласка, введіть коректні числові значення.")

print(f"\n{'x':^10} | {'F(x)':^15}")
print("-" * 28)

current_x = x_start

#кінцеві дані

while current_x <= x_end:
    y = 0.0
    
    if current_x > 9:
        y = math.sqrt(current_x)
    elif 2 < current_x <= 9:
        y = 5 * math.exp(-current_x)
    elif 1 < current_x <= 2:
        y = math.exp(current_x)
    else: # x <= 1
        y = math.cos(current_x)
        
    print(f"{current_x:^10.2f} | {y:^15.4f}")
    current_x += dx