import configparser


class Config:
    def __init__(self, filename):
        self.filename = filename
        self.config = configparser.ConfigParser()

    def load(self):
        self.config.read(self.filename)


class DatabaseConfig(Config):
    def __init__(self, filename):
        super().__init__(filename)

    def validate(self):
        required_keys = [
            "host",
            "port",
            "user",
            "password",
            "database"
        ]

        if "DATABASE" not in self.config:
            print("DATABASE section not found")
            return False

        for key in required_keys:
            if key not in self.config["DATABASE"]:
                print(f"Missing key: {key}")
                return False

        return True

    def display(self):
        if self.validate():
            print("Database Configuration")
            print("----------------------")
            print("Host:", self.config["DATABASE"]["host"])
            print("Port:", self.config["DATABASE"]["port"])
            print("User:", self.config["DATABASE"]["user"])
            print("Database:", self.config["DATABASE"]["database"])


db = DatabaseConfig("db.ini")

db.load()
db.display()