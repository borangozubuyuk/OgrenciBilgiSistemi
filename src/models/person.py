class Person:
    """
    Person sınıfı temel kişi bilgilerini tutar.
    Encapsulation için değişkenler private tanımlanmıştır.
    """

    def __init__(self, person_id, name, surname):
        self.__person_id = person_id
        self.__name = name
        self.__surname = surname

    def get_person_id(self):
        return self.__person_id

    def get_name(self):
        return self.__name

    def get_surname(self):
        return self.__surname

    def set_name(self, name):
        if name.strip():
            self.__name = name

    def set_surname(self, surname):
        if surname.strip():
            self.__surname = surname

    def get_full_name(self):
        return f"{self.__name} {self.__surname}"

    def get_info(self):
        return f"ID: {self.__person_id}, Ad Soyad: {self.get_full_name()}"