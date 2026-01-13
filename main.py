from collections import UserDict


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    """Обов'язкове поле імені"""
    pass


class Phone(Field):
    """Поле телефону з валідацією (10 цифр)"""

    def __init__(self, value):
        if not (isinstance(value, str) and value.isdigit() and len(value) == 10):
            raise ValueError("Phone number must contain exactly 10 digits")
        super().__init__(value)


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone):
        """Додає телефон"""
        self.phones.append(Phone(phone))

    def remove_phone(self, phone):
        """Видаляє телефон"""
        phone_obj = self.find_phone(phone)
        if phone_obj:
            self.phones.remove(phone_obj)

    def edit_phone(self, old_phone, new_phone):
        """Редагує існуючий телефон"""
        phone_obj = self.find_phone(old_phone)
        if not phone_obj:
            raise ValueError("Phone number not found")
        phone_obj.value = Phone(new_phone).value

    def find_phone(self, phone):
        """Шукає телефон"""
        for p in self.phones:
            if p.value == phone:
                return p
        return None

    def __str__(self):
        return (
            f"Contact name: {self.name.value}, "
            f"phones: {'; '.join(p.value for p in self.phones)}"
        )


class AddressBook(UserDict):
    def add_record(self, record):
        """Додає запис"""
        self.data[record.name.value] = record

    def find(self, name):
        """Знаходить запис за ім'ям"""
        return self.data.get(name)

    def delete(self, name):
        """Видаляє запис за ім'ям"""
        self.data.pop(name, None)
