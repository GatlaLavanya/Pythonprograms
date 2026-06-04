import configparser
config=configparser.ConfigParser()
config.read("./config/config.ini")
class configReader:
    @classmethod
    def get_browser(cls):
        return cls.config.get("DEFAULT","browser")
    @classmethod
    def get_url(cls):
        return cls.config.get("DEFAULT","BaseUrl")
    @classmethod
    def get_username(cls):
        return cls.config.get("DEFAULT","username")
    @classmethod
    def get_password(cls):
        return cls.config.get("DEFAULT","password")
    print(config.sections())