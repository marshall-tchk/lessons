"""
ИСТОЧНИК: https://habr.com/ru/amp/publications/754400/
"""

import sqlite3

"""
Оператор "INSERT" (добавление данных). Добавление данных в таблицу "Users":
"""

# устанавливаем соединение с базой данных
connection = sqlite3.connect("sqlite_l3.db")
cursor = connection.cursor()

# добавляем нового пользователя
cursor.execute('INSERT INTO Users (username, email, age) VALUES (?, ?, ?)', ('newuser', 'newuser@example.com', 28))

# сохраняем изменения и закрываем соединение
connection.commit()
connection.close()