"""
ИСТОЧНИК: https://habr.com/ru/amp/publications/754400/
"""

import sqlite3

"""
Оператор "UPDATE" (обновление данных). Изменение возраста пользователя в таблице "Users":
"""

# устанавливаем соединение с базой данных
connection = sqlite3.connect("sqlite_l4.db")
cursor = connection.cursor()

# обновляем возраст пользователя "newuser"
cursor.execute('UPDATE Users SET age = ? WHERE username = ?', (29, 'newuser'))

# сохраняем изменения и закрываем соединение
connection.commit()
connection.close()