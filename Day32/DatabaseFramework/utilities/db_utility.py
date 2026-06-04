import mysql.connector
from config.db_config import DB_CONFIG

class DBUtility:

    def connect(self):
        self.connection = mysql.connector.connect(**DB_CONFIG)
        self.cursor = self.connection.cursor(dictionary=True)

    def execute_select(self, query):
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def execute_insert(self, query, values):
        self.cursor.execute(query, values)
        self.connection.commit()

    def execute_update(self, query, values):
        self.cursor.execute(query, values)
        self.connection.commit()

    def close_connection(self):
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()