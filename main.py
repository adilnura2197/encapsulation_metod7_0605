class User:
    def __init__(self, username, email, password):
        self.username = username
        self._email = email
        self.__password = password

    def login(self, pw):
        print(self.__password == pw)

    def change_password(self, old, new):
        if self.__password == old:
            self.__password = new
            print("Password changed")
        else:
            print("Wrong password")

    def info(self):
        print(f"Username: {self.username}")
        print(f"Email: {self._email}")


u1 = User("Ali", "ali@gmail.com", "1234")

u1.login("1234")
u1.change_password("1234", "5678")
u1.login("1234")
