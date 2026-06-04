class Utils:
    @staticmethod
    def validate_title(driver,expected_title):
        return expected_title in driver.title