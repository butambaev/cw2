import sqlite3
from db import queries
from config import path_db

def start_db():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.CREATE_SHOPPING)
    print("База подключена")
    conn.commit()
    conn.close()

def add_new(item_name, quantity):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.ADD_ITEM, (item_name, quantity))
    conn.commit()
    item_id = cursor.lastrowid
    conn.close()
    return item_id

def get_list(filter_type):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()

    if filter_type == "bought":
        cursor.execute(queries.GET_BOUGHT)
    elif filter_type == "notbought":
        cursor.execute(queries.GET_NOT_BOUGHT)
    else:
        cursor.execute(queries.GET_ALL)

    result = cursor.fetchall()
    conn.close()
    return result

def change_item(item_id, newname=None, bought=None):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()

    if newname is not None:
        cursor.execute("UPDATE shopping SET item = ? WHERE id = ?", (newname, item_id))
    elif bought is not None:
        cursor.execute("UPDATE shopping SET purchased = ? WHERE id = ?", (bought, item_id))

    conn.commit()
    conn.close()

def remove_item(item_id):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.DELETE_ITEM, (item_id,))
    conn.commit()
    conn.close()

def remove_done():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.DELETE_DONE)
    conn.commit()
    conn.close()
