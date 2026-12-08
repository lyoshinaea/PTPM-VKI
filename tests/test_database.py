import unittest
import sqlite3

from src.database import DatabaseRepository


class TestDatabaseRepository(unittest.TestCase):

    def setUp(self):
        self.repository = DatabaseRepository(":memory:")

    def tearDown(self):
        self.repository.close()




    def test_add_success(self):
        comment_id = 1
        username = "Alex"
        message = "<p>Привет!<p>"
        result = self.repository.add(comment_id, username, message)

        self.assertTrue(result)
        self.assertEqual(self.repository.get_by_id(comment_id), {"id": comment_id, "name": username, "message": message})




    def test_duplicate_id(self):
        self.repository.add(1, "Alex", "Первый комментарий")

        with self.assertRaises(sqlite3.IntegrityError):
            self.repository.add(1, "Anna", "Второй комментарий")


    def test_add_invalid_id_type(self):
        with self.assertRaises(TypeError):
            self.repository.add("1", "Alex", "Привет")


    def test_add_username_too_long(self):
        username ="A" * 257
        with self.assertRaises(ValueError):
            self.repository.add(1, username, "Привет")



    def test_add_message_too_long(self):
        message = "A" * 8097
        with self.assertRaises(ValueError):
            self.repository.add(1, "Alex", message)



    def test_add_max_length(self):
        username = "A" * 256
        message = "B" * 8096
        result = self.repository.add(1, username, message)
        self.assertTrue(result)




    def test_get_by_id_success(self):
        self.repository.add(1, "Alex", "Привет!")
        result = self.repository.get_by_id(1)
        expected = {"id": 1,"name": "Alex","message": "Привет!"}
        self.assertEqual(result, expected)



    def test_get_by_id_not_found(self):
        result = self.repository.get_by_id(999)
        self.assertIsNone(result)




    def test_get_by_name_success(self):
        self.repository.add(1, "Alex", "Первый комментарий")
        self.repository.add(2, "Alex", "Второй комментарий")
        self.repository.add(3, "Anna", "Привет!")
        result = self.repository.get_by_name("Alex")
        expected = [{"id": 1,"name": "Alex","message": "Первый комментарий"},{"id": 2,"name": "Alex","message": "Второй комментарий"}]
        self.assertEqual(result, expected)





    def test_get_by_name_not_found(self):
        self.repository.add(1, "Alex", "Привет!")
        result = self.repository.get_by_name("Anna")
        self.assertEqual(result, [])





    def test_update_success(self):
        self.repository.add(1, "Alex", "Старый текст")
        result = self.repository.update(1, "Новый текст")
        self.assertTrue(result)
        expected = {"id": 1,"name": "Alex","message": "Новый текст"}
        self.assertEqual(self.repository.get_by_id(1),expected)




    def test_update_not_found(self):
        result = self.repository.update(999, "Новый текст")
        self.assertFalse(result)

    def test_update_message_too_long(self):
        self.repository.add(1, "Alex", "Старый текст")
        with self.assertRaises(ValueError):
            self.repository.update(1, "A" * 8097)
        comment = self.repository.get_by_id(1)
        self.assertEqual(comment["message"], "Старый текст")


    def test_delete_success(self):
        self.repository.add(1, "Alex", "Привет!")
        self.repository.add(2, "Anna", "Спасибо!")
        result = self.repository.delete(1)
        self.assertTrue(result)
        self.assertIsNone(self.repository.get_by_id(1))
        self.assertIsNotNone(self.repository.get_by_id(2))

    def test_delete_not_found(self):
        result = self.repository.delete(999)
        self.assertFalse(result)
