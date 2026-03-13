"""
ИСТОЧНИК: https://habr.com/ru/amp/publications/754400/
"""

import sqlite3

"""
Использование SQL-запросов для извлечения данных из таблиц:
"""

# устанавливаем соединение с базой данных
connection = sqlite3.connect("sqlite_l6.db")
cursor = connection.cursor()

# выбираем всех пользователей
cursor.execute("SELECT * FROM Users")
users = cursor.fetchall()

print("ПРИМЕР 1")
# выводим результаты
for user in users:
  print(user)
print("\n")

# закрываем соединение
connection.close()

"""
Выполнение сложных запросов с использованием операторов "SELECT", "FROM", "WHERE", "GROUP BY", "HAVING" и "ORDER BY".
Эти операторы позволяют фильтровать, группировать и сортировать данные для получения нужных результатов.
"""

"""
"SELECT" (выбор определённых столбцов из таблицы), "FROM", "WHERE":
"""

# устанавливаем соединение с базой данных
connection = sqlite3.connect("sqlite_l6.db")
cursor = connection.cursor()

# выбираем имена и возраст пользователей старше 29 лет
cursor.execute("SELECT username, age FROM Users WHERE age > ?", (29,))
results = cursor.fetchall()

print("ПРИМЕР 2")
for row in results:
  print(row)
print("\n")

# закрываем соединение
connection.close()

"""
"GROUP BY" (группировка данных по определённым столбцам) и "HAVING" (фильтрация результатов групп; применяется к агрегатным функциям):
"""

# устанавливаем соединение с базой данных
connection = sqlite3.connect("sqlite_l6.db")
cursor = connection.cursor()

# получаем средний возраст пользователей для каждого возраста
cursor.execute('SELECT age, AVG(age) FROM Users GROUP BY age') # AVG - вычисление среднего значения
results = cursor.fetchall()

print("ПРИМЕР 3.1")
for row in results:
    print(row)
print("\n")

# фильтруем группы по среднему возрасту больше 29
cursor.execute('SELECT age, AVG(age) FROM Users GROUP BY age HAVING AVG(age) > ?', (29,)) # AVG - вычисление среднего значения
filtered_results = cursor.fetchall()

print("ПРИМЕР 3.2")
for row in filtered_results:
    print(row)
print("\n")

# закрываем соединение
connection.close()

"""
"ORDER BY" (сортировка результатов по указанным столбцам):
"""

# устанавливаем соединение с базой данных
connection = sqlite3.connect("sqlite_l6.db")
cursor = connection.cursor()

# выбираем и сортируем пользователей по возрасту (по убыванию)
cursor.execute('SELECT username, age FROM Users ORDER BY age DESC')
results = cursor.fetchall()

print("ПРИМЕР 4")
for row in results:
  print(row)
print("\n")

# закрываем соединение
connection.close()