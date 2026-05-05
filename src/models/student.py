from models.person import Person


class Student(Person):
    """
    Student sınıfı Person sınıfından kalıtım alır.
    Bu şekilde inheritance kullanılmış olur.
    """

    def __init__(self, student_id, name, surname, student_number, department, midterm=0, final=0):
        super().__init__(student_id, name, surname)
        self.__student_number = student_number
        self.__department = department
        self.__midterm = midterm
        self.__final = final

    def get_student_number(self):
        return self.__student_number

    def get_department(self):
        return self.__department

    def get_midterm(self):
        return self.__midterm

    def get_final(self):
        return self.__final

    def set_department(self, department):
        if department.strip():
            self.__department = department

    def set_midterm(self, midterm):
        self.__midterm = midterm

    def set_final(self, final):
        self.__final = final

    def calculate_average(self):
        return (self.__midterm * 0.4) + (self.__final * 0.6)

    def calculate_letter_grade(self):
        average = self.calculate_average()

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

    def get_status(self):
        return "Geçti" if self.calculate_average() >= 50 else "Kaldı"

    # Polymorphism: Person sınıfındaki get_info metodu burada farklı çalışır.
    def get_info(self):
        return (
            f"No: {self.__student_number}, "
            f"Ad Soyad: {self.get_full_name()}, "
            f"Bölüm: {self.__department}, "
            f"Ortalama: {self.calculate_average():.2f}, "
            f"Durum: {self.get_status()}"
        )