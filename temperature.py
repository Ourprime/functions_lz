def celsius_to_fahrenheit(celsius): # объявление функции
    return celsius * 9 / 5 + 32 # формула перевода
def main(): # главная функция
    celsius = float(input("Введите температуру в градусах Цельсия: ")) # ввод температуры
    fahrenheit = celsius_to_fahrenheit(celsius) # вызов функции
    print(f"{celsius}°C = {fahrenheit:.2f}°F") # вывод результата
main() # запуск программы
