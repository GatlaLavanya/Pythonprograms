import pytest
from utilities.db_utility import DBUtility

@pytest.fixture
def db():
    database = DBUtility()
    database.connect()
    yield database
    database.close_connection()
def test_select_query(db):
    query = "SELECT * FROM employees"
    result = db.execute_select(query)

    assert len(result) >= 0   # table accessible
def test_insert_data(db):
    query = "INSERT INTO employees(name, department) VALUES(%s, %s)"
    values = ("lavanya", "qa")

    db.execute_insert(query, values)

    result = db.execute_select(
        "SELECT * FROM employees WHERE name='lavanya'"
    )

    assert len(result) == 1
def test_update_data(db):
    query = "UPDATE employees SET department=%s WHERE name=%s"
    values = ("automation", "lavanya")

    db.execute_update(query, values)

    result = db.execute_select(
        "SELECT * FROM employees WHERE name='lavanya'"
    )

    assert result[0]["department"] == "automation"