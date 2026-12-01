def is_even(number: int) -> bool: # объявление функции
    return number % 2 == 0 # проверка чётности
def main() -> None: # главная функция
    vvodchisla = int(input("Введите целое число: ")) # ввод числа
    if is_even(vvodchisla): # если чётное
        print(f"Число {vvodchisla} — четное.") # вывод чётного
    else: # то
        print(f"Число {vvodchisla} — нечетное.") # вывод нечётного

main() # запуск программы
