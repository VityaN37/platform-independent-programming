# Личная визитка
# Программа запрашивает данные пользователя и выводит их в красивой рамке

import datetime  # для получения текущего года

# Получение текущего года автоматически
current_year = datetime.datetime.now().year

# Запрос данных у пользователя
name = input("Введите ваше имя: ")
surname = input("Введите вашу фамилию: ")
birth_year = int(input("Введите год рождения: "))
height = float(input("Введите ваш рост (см): "))

# Вычисление возраста
age = current_year - birth_year

# Оформление рамки
border_line = "*" * 48  # длина рамки 48 символов
print("\n" + border_line)
print("*                 Личная визитка                  *")
print(border_line)

# Вывод данных в форматированном виде
print(f"* Имя: {name:<37} *")
print(f"* Фамилия: {surname:<33} *")
print(f"* Год рождения: {birth_year:<28} *")
print(f"* Возраст: {age:<33} *")
print(f"* Рост: {height:<35} *")
print(border_line)