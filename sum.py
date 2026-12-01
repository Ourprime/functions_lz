import numpy as np #импорт библиотеки
def sum_numbers(numbers):
    total = 0
    for num in numbers:
        total += num
    return total

def main():
    my_list = (map(float,input("Введите число через пробел")))
    result = sum_numbers(my_list)
    print(f"Сумма чисел в списке: {result}")


main()
