"""
ИСТОЧНИК: https://habr.com/ru/amp/publications/754400/
"""

import sqlite3

"""
Индексы позволяют ускорить выполнение запросов. Создадим индекс для столбца email в таблице Users:
"""

# устанавливаем соединение с базой данных
connection = sqlite3.connect("sqlite_l2.db")
cursor = connection.cursor()

# создаем индекс для столбца "email"
cursor.execute('CREATE INDEX idx_email ON Users (email)')

# сохраняем изменения и закрываем соединение
connection.commit()
connection.close()