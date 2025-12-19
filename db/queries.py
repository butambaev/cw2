CREATE_SHOPPING = """
CREATE TABLE IF NOT EXISTS shopping (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    item TEXT NOT NULL,
    quantity INTEGER DEFAULT 1,
    purchased INTEGER DEFAULT 0
)
"""

ADD_ITEM = "INSERT INTO shopping (item, quantity) VALUES (?, ?)"

GET_ALL = "SELECT id, item, quantity, purchased FROM shopping"

GET_BOUGHT = "SELECT id, item, quantity, purchased FROM shopping WHERE purchased = 1"

GET_NOT_BOUGHT = "SELECT id, item, quantity, purchased FROM shopping WHERE purchased = 0"

UPDATE_ITEM = "UPDATE shopping SET item = ?, quantity = ? WHERE id = ?"

UPDATE_DONE = "UPDATE shopping SET purchased = ? WHERE id = ?"

DELETE_ITEM = "DELETE FROM shopping WHERE id = ?"

DELETE_DONE = "DELETE FROM shopping WHERE purchased = 1"
