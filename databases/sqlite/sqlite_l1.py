"""
ИСТОЧНИК: https://habr.com/ru/amp/publications/754400/
"""

import sqlite3

"""
Графические интерфейсы, позволяющие просматривать, редактировать и управлять данными в базе SQLite:
    1. DB Browser for SQLite (оф. сайт: https://sqlitebrowser.org/)
    2. SQLite Studio
"""

# создаем подключение к базе данных (будет создан файл "sqlite_l1.db")
connection = sqlite3.connect("sqlite_l1.db") # объект соединения (связь между кодом и фактической БД)
cursor = connection.cursor() # "курсор" для выполнения SQL-запросов (+ получение результатов запросов) и операций с базой данных

# создаём таблицу "Users"
cursor.execute('''
CREATE TABLE IF NOT EXISTS Users (
id INTEGER PRIMARY KEY,
username TEXT NOT NULL,
email TEXT NOT NULL,
age INTEGER
)
''')

# сохраняем изменения и закрываем соединение
connection.commit()
connection.close()

"""
Мы по сути говорим Python:
    1. Подключись к базе данных "sqlite_l1.db"
    2. Если таблица не существует (NOT EXISTS), то создай таблицу с названием "Users"
    3. Если таблица существует (EXISTS), то пропускай создание таблиц
    4. Создай данные id как 'INTEGER', сделав первичным ключом
    5. Создай username, email и без NULL (чтобы не был пустым)
    6. Сохрани изменение и закрой соединение
"""

"""
Основные типы данных:
    1. INTEGER: Целые числа
    2. TEXT: Текстовые данные
    3. REAL: Числа с плавающей запятой
    4. BLOB: Двоичные данные
"""