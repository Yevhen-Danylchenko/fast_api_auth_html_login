class User:
    def __init__(self, name: str, lastname: str, email: str, password: str):
        self.name = name
        self.lastname = lastname
        self.email = email
        self.password = password

    def get_info(self) -> str:
        return f"{self.name}, {self.lastname}, {self.email}, {self.password}\n"


