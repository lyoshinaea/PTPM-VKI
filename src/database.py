import sqlite3

class DatabaseRepository:
    def __init__(self, db_path:str):
        self.connection = sqlite3.connect(db_path)
        self.connection.row_factory = sqlite3.Row
        self._create_table()



    def _create_table(self):
        query = """
        CREATE TABLE IF NOT EXISTS comments (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL CHECK(length(name) <= 256),
            message TEXT NOT NULL CHECK(length(message) <= 8096 )
            )        
        """

        self.connection.execute(query)
        self.connection.commit()



    def close(self):
        self.connection.close()



    @staticmethod
    def _validate_id(comment_id: int):
        if type(comment_id)  is not int:
            raise TypeError("ID должен быть целым числом")


    @staticmethod
    def _validate_username(username: str):
        if type(username) is not str:
            raise TypeError("Имя пользователя должно быть строкой")

        if len(username) > 256:
            raise ValueError("Имя пользователя не должно превышать больше 256 символов")


    @staticmethod
    def _validate_message(message: str):
        if type(message) is not str:
            raise TypeError("Сообщение должно быть строкой")

        if len(message) > 8096:
            raise ValueError("Сообщение не должно превышать больше 8096 символов")


    def add(self, comment_id: int, username: str, message: str) -> bool:
        self._validate_id(comment_id)
        self._validate_username(username)
        self._validate_message(message)
        query = """
            INSERT INTO comments (id, name, message) 
            VALUES (?, ?, ?)
            """

        with self.connection:
            self.connection.execute(query, (comment_id, username, message))

        return True


    def get_by_id(self, comment_id: int) -> dict | None:
        self._validate_id(comment_id)
        query = """
                SELECT id, name, message
                FROM comments
                WHERE id = ?
            """
        cursor = self.connection.execute(query, (comment_id,))
        row = cursor.fetchone()
        return dict(row) if row is not None else None

    def get_by_name(self, username: str) -> list[dict]:
        self._validate_username(username)
        query = """
            SELECT id, name, message
            FROM comments
            WHERE name = ?
            ORDER BY id
        """

        cursor = self.connection.execute(query, (username,))
        rows = cursor.fetchall()
        return [dict(row) for row in rows]




    def update(self, comment_id: int, new_message: str) -> bool:
        self._validate_id(comment_id)
        self._validate_message(new_message)
        query = """
        UPDATE comments
        SET message = ?
        WHERE id = ?
        """

        with self.connection:
            cursor = self.connection.execute(query, (new_message, comment_id))

        return cursor.rowcount > 0



    def delete(self, comment_id: int) -> bool:
        self._validate_id(comment_id)
        query = """
        DELETE FROM comments
        WHERE id = ?
        """
        with self.connection:
            cursor = self.connection.execute(query, (comment_id,))

        return cursor.rowcount > 0



