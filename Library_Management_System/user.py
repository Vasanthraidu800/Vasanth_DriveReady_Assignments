from abc import ABC, abstractmethod


class User(ABC):

    _total_users = 0

    def __init__(self, name="", contact_info=""):
        self._user_id = User.generate_unique_id()
        self._name = name
        self._contact_info = contact_info

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value

    @property
    def contact_info(self):
        return self._contact_info

    @contact_info.setter
    def contact_info(self, value):
        self._contact_info = value

    @classmethod
    def copy_of(cls, user):
        return cls(user.name, user.contact_info)

    @abstractmethod
    def display_dashboard(self):
        pass

    @abstractmethod
    def can_borrow_books(self):
        pass

    @classmethod
    def get_total_users(cls):
        return User._total_users

    @staticmethod
    def generate_unique_id():
        User._total_users += 1
        return str(User._total_users)