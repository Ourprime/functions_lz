import numpy as np  # импорт библиотеки
def sum_numbers(numbers):  # объявление функции
    total = 0  # обнуление счётчика
    for num in numbers:  # цикл перебора
        total += num  # сложение чисел
    return total  # возврат результата

def main():  # главная функция
    my_list = map(float, input("Введите числа через пробел: ").split())  # ввод чисел
    result = sum_numbers(my_list)  # вызов функции
    print(f"Сумма чисел в списке: {result}")  # вывод ответа

main()  # запуск программы
