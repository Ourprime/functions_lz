import math  # Импорт библиотеки
def squareandlength(radius):  # Объявление функции

  square = math.pi * (radius**2)  # Вычисление площади круга
  length = 2 * math.pi * radius  # Вычисление длины окружности
  return square, length  # Возврат площади и длины

def main():  # Объявление главной функции
  radius = float(
      input("Введите радиус круга: ")
  )  # Ввод и преобразование радиуса в число
  if radius < 0:  # Проверка на отрицательное число
    print(
        "Ошибка: радиус не может быть отрицательным."
    )  # Вывод ошибки о минусе
    return  # Выход из функции

  square, length = squareandlength(radius)  # Вызов функции
  print(f"Площадь круга: {square:.2f}")  # Вывод площади 
  print(f"Длина окружности: {length:.2f}")  # Вывод длины 

main()  # Запуск
