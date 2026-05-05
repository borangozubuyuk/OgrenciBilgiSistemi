import tkinter as tk
from tkinter import ttk, messagebox

from src.services.db import DatabaseManager


class StudentInformationSystemApp:
    """
    Öğrenci Bilgi Sistemi arayüz sınıfı.
    Tkinter kullanılarak kullanıcı ekranları oluşturulur.
    """

    def __init__(self, root):
        self.root = root
        self.root.title("Öğrenci Bilgi Sistemi")
        self.root.geometry("950x600")
        self.root.resizable(False, False)

        self.db = DatabaseManager()
        self.selected_student_id = None

        self.create_login_screen()

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def create_login_screen(self):
        self.clear_screen()

        title = tk.Label(self.root, text="Öğrenci Bilgi Sistemi", font=("Arial", 24, "bold"))
        title.pack(pady=40)

        frame = tk.Frame(self.root)
        frame.pack(pady=20)

        tk.Label(frame, text="Kullanıcı Adı:", font=("Arial", 12)).grid(row=0, column=0, padx=10, pady=10)
        self.username_entry = tk.Entry(frame, font=("Arial", 12))
        self.username_entry.grid(row=0, column=1, padx=10, pady=10)

        tk.Label(frame, text="Şifre:", font=("Arial", 12)).grid(row=1, column=0, padx=10, pady=10)
        self.password_entry = tk.Entry(frame, show="*", font=("Arial", 12))
        self.password_entry.grid(row=1, column=1, padx=10, pady=10)

        login_button = tk.Button(
            self.root,
            text="Giriş Yap",
            font=("Arial", 12, "bold"),
            width=20,
            command=self.login
        )
        login_button.pack(pady=20)

        info = tk.Label(self.root, text="Kullanıcı adı: admin | Şifre: 1234", font=("Arial", 10))
        info.pack()

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if username == "admin" and password == "1234":
            self.create_main_screen()
        else:
            messagebox.showerror("Hatalı Giriş", "Kullanıcı adı veya şifre yanlış!")

    def create_main_screen(self):
        self.clear_screen()

        title = tk.Label(self.root, text="Öğrenci Yönetim Paneli", font=("Arial", 20, "bold"))
        title.pack(pady=10)

        form_frame = tk.Frame(self.root)
        form_frame.pack(pady=10)

        tk.Label(form_frame, text="Ad:").grid(row=0, column=0, padx=5, pady=5)
        self.name_entry = tk.Entry(form_frame)
        self.name_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Soyad:").grid(row=0, column=2, padx=5, pady=5)
        self.surname_entry = tk.Entry(form_frame)
        self.surname_entry.grid(row=0, column=3, padx=5, pady=5)

        tk.Label(form_frame, text="Öğrenci No:").grid(row=1, column=0, padx=5, pady=5)
        self.number_entry = tk.Entry(form_frame)
        self.number_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Bölüm:").grid(row=1, column=2, padx=5, pady=5)
        self.department_entry = tk.Entry(form_frame)
        self.department_entry.grid(row=1, column=3, padx=5, pady=5)

        tk.Label(form_frame, text="Vize:").grid(row=2, column=0, padx=5, pady=5)
        self.midterm_entry = tk.Entry(form_frame)
        self.midterm_entry.grid(row=2, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Final:").grid(row=2, column=2, padx=5, pady=5)
        self.final_entry = tk.Entry(form_frame)
        self.final_entry.grid(row=2, column=3, padx=5, pady=5)

        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="Ekle", width=12, command=self.add_student).grid(row=0, column=0, padx=5)
        tk.Button(button_frame, text="Güncelle", width=12, command=self.update_student).grid(row=0, column=1, padx=5)
        tk.Button(button_frame, text="Sil", width=12, command=self.delete_student).grid(row=0, column=2, padx=5)
        tk.Button(button_frame, text="Listele", width=12, command=self.list_students).grid(row=0, column=3, padx=5)
        tk.Button(button_frame, text="Temizle", width=12, command=self.clear_entries).grid(row=0, column=4, padx=5)

        search_frame = tk.Frame(self.root)
        search_frame.pack(pady=5)

        tk.Label(search_frame, text="Ara:").grid(row=0, column=0, padx=5)
        self.search_entry = tk.Entry(search_frame, width=30)
        self.search_entry.grid(row=0, column=1, padx=5)
        tk.Button(search_frame, text="Ara", command=self.search_student).grid(row=0, column=2, padx=5)

        columns = ("id", "name", "surname", "number", "department", "midterm", "final", "average", "letter", "status")
        self.table = ttk.Treeview(self.root, columns=columns, show="headings", height=12)

        headings = {
            "id": "ID",
            "name": "Ad",
            "surname": "Soyad",
            "number": "Öğrenci No",
            "department": "Bölüm",
            "midterm": "Vize",
            "final": "Final",
            "average": "Ortalama",
            "letter": "Harf",
            "status": "Durum"
        }

        for column in columns:
            self.table.heading(column, text=headings[column])
            self.table.column(column, width=90)

        self.table.pack(pady=10)
        self.table.bind("<ButtonRelease-1>", self.select_student)

        self.list_students()

    def validate_inputs(self):
        name = self.name_entry.get().strip()
        surname = self.surname_entry.get().strip()
        number = self.number_entry.get().strip()
        department = self.department_entry.get().strip()
        midterm = self.midterm_entry.get().strip()
        final = self.final_entry.get().strip()

        if not name or not surname or not number or not department or not midterm or not final:
            messagebox.showwarning("Eksik Bilgi", "Lütfen tüm alanları doldurun.")
            return None

        try:
            midterm = float(midterm)
            final = float(final)

            if not (0 <= midterm <= 100 and 0 <= final <= 100):
                messagebox.showwarning("Hatalı Not", "Notlar 0 ile 100 arasında olmalıdır.")
                return None

        except ValueError:
            messagebox.showerror("Hatalı Giriş", "Vize ve final notu sayı olmalıdır.")
            return None

        return name, surname, number, department, midterm, final

    def calculate_average(self, midterm, final):
        return (midterm * 0.4) + (final * 0.6)

    def calculate_letter_grade(self, average):
        if average >= 85:
            return "AA"
        elif average >= 70:
            return "BB"
        elif average >= 60:
            return "CC"
        elif average >= 50:
            return "DD"
        else:
            return "FF"

    def add_student(self):
        data = self.validate_inputs()

        if data is None:
            return

        result = self.db.add_student(*data)

        if result is True:
            messagebox.showinfo("Başarılı", "Öğrenci başarıyla eklendi.")
            self.clear_entries()
            self.list_students()
        else:
            messagebox.showerror("Hata", result)

    def list_students(self):
        for row in self.table.get_children():
            self.table.delete(row)

        students = self.db.list_students()

        for student in students:
            student_id, name, surname, number, department, midterm, final = student
            average = self.calculate_average(midterm, final)
            letter = self.calculate_letter_grade(average)
            status = "Geçti" if average >= 50 else "Kaldı"

            self.table.insert(
                "",
                "end",
                values=(student_id, name, surname, number, department, midterm, final, f"{average:.2f}", letter, status)
            )

    def select_student(self, event):
        selected = self.table.focus()

        if not selected:
            return

        values = self.table.item(selected, "values")
        self.selected_student_id = values[0]

        self.name_entry.delete(0, tk.END)
        self.name_entry.insert(0, values[1])

        self.surname_entry.delete(0, tk.END)
        self.surname_entry.insert(0, values[2])

        self.number_entry.delete(0, tk.END)
        self.number_entry.insert(0, values[3])

        self.department_entry.delete(0, tk.END)
        self.department_entry.insert(0, values[4])

        self.midterm_entry.delete(0, tk.END)
        self.midterm_entry.insert(0, values[5])

        self.final_entry.delete(0, tk.END)
        self.final_entry.insert(0, values[6])

    def update_student(self):
        if self.selected_student_id is None:
            messagebox.showwarning("Seçim Yok", "Lütfen güncellenecek öğrenciyi tablodan seçin.")
            return

        data = self.validate_inputs()

        if data is None:
            return

        result = self.db.update_student(self.selected_student_id, *data)

        if result is True:
            messagebox.showinfo("Başarılı", "Öğrenci bilgileri güncellendi.")
            self.clear_entries()
            self.list_students()
        else:
            messagebox.showerror("Hata", result)

    def delete_student(self):
        if self.selected_student_id is None:
            messagebox.showwarning("Seçim Yok", "Lütfen silinecek öğrenciyi tablodan seçin.")
            return

        answer = messagebox.askyesno("Silme Onayı", "Seçili öğrenciyi silmek istiyor musunuz?")

        if answer:
            result = self.db.delete_student(self.selected_student_id)

            if result is True:
                messagebox.showinfo("Başarılı", "Öğrenci silindi.")
                self.clear_entries()
                self.list_students()
            else:
                messagebox.showerror("Hata", result)

    def search_student(self):
        keyword = self.search_entry.get().strip()

        if not keyword:
            messagebox.showwarning("Arama", "Arama yapmak için bir kelime girin.")
            return

        for row in self.table.get_children():
            self.table.delete(row)

        students = self.db.search_student(keyword)

        for student in students:
            student_id, name, surname, number, department, midterm, final = student
            average = self.calculate_average(midterm, final)
            letter = self.calculate_letter_grade(average)
            status = "Geçti" if average >= 50 else "Kaldı"

            self.table.insert(
                "",
                "end",
                values=(student_id, name, surname, number, department, midterm, final, f"{average:.2f}", letter, status)
            )

    def clear_entries(self):
        self.selected_student_id = None

        self.name_entry.delete(0, tk.END)
        self.surname_entry.delete(0, tk.END)
        self.number_entry.delete(0, tk.END)
        self.department_entry.delete(0, tk.END)
        self.midterm_entry.delete(0, tk.END)
        self.final_entry.delete(0, tk.END)