"""
ИСТОЧНИК: https://habr.com/ru/amp/publications/754400/
"""

import sqlite3

"""
Оператор "DELETE" (удаление данных). Удаление пользователя с именем "newuser":
"""

# устанавливаем соединение с базой данных
connection = sqlite3.connect("sqlite_l5.db")
cursor = connection.cursor()

# удаляем пользователя "newuser"
cursor.execute('DELETE FROM Users WHERE username = ?', ('newuser',))

# сохраняем изменения и закрываем соединение
connection.commit()
connection.close()