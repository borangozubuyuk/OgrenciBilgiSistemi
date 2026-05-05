import sqlite3
import os


class DatabaseManager:
    """
    Veritabanı işlemlerini yöneten sınıf.
    Öğrenci ekleme, silme, güncelleme, listeleme ve arama burada yapılır.
    """

    def __init__(self):
        base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        database_dir = os.path.join(base_dir, "database")

        if not os.path.exists(database_dir):
            os.makedirs(database_dir)

        self.database_path = os.path.join(database_dir, "school.db")
        self.create_table()

    def connect(self):
        return sqlite3.connect(self.database_path)

    def create_table(self):
        try:
            connection = self.connect()
            cursor = connection.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS students (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    surname TEXT NOT NULL,
                    student_number TEXT UNIQUE NOT NULL,
                    department TEXT NOT NULL,
                    midterm REAL DEFAULT 0,
                    final REAL DEFAULT 0
                )
            """)

            connection.commit()
            connection.close()

        except sqlite3.Error as error:
            print("Veritabanı tablo oluşturma hatası:", error)

    def add_student(self, name, surname, student_number, department, midterm, final):
        try:
            connection = self.connect()
            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO students 
                (name, surname, student_number, department, midterm, final)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (name, surname, student_number, department, midterm, final))

            connection.commit()
            connection.close()
            return True

        except sqlite3.IntegrityError:
            return "Bu öğrenci numarası zaten kayıtlı."

        except sqlite3.Error as error:
            return f"Veritabanı hatası: {error}"

    def list_students(self):
        try:
            connection = self.connect()
            cursor = connection.cursor()

            cursor.execute("SELECT * FROM students")
            students = cursor.fetchall()

            connection.close()
            return students

        except sqlite3.Error as error:
            print("Listeleme hatası:", error)
            return []

    def delete_student(self, student_id):
        try:
            connection = self.connect()
            cursor = connection.cursor()

            cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))

            connection.commit()
            connection.close()
            return True

        except sqlite3.Error as error:
            return f"Silme hatası: {error}"

    def update_student(self, student_id, name, surname, student_number, department, midterm, final):
        try:
            connection = self.connect()
            cursor = connection.cursor()

            cursor.execute("""
                UPDATE students
                SET name = ?, surname = ?, student_number = ?, department = ?, midterm = ?, final = ?
                WHERE id = ?
            """, (name, surname, student_number, department, midterm, final, student_id))

            connection.commit()
            connection.close()
            return True

        except sqlite3.IntegrityError:
            return "Bu öğrenci numarası başka bir öğrencide var."

        except sqlite3.Error as error:
            return f"Güncelleme hatası: {error}"

    def search_student(self, keyword):
        try:
            connection = self.connect()
            cursor = connection.cursor()

            cursor.execute("""
                SELECT * FROM students
                WHERE name LIKE ? OR surname LIKE ? OR student_number LIKE ?
            """, (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%"))

            students = cursor.fetchall()

            connection.close()
            return students

        except sqlite3.Error as error:
            print("Arama hatası:", error)
            return []