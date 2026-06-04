#from behave import *
from behave import given,when,then
from pages.login_page import LoginPage
@given('user open login page')
def open_login_page(context):
    context.driver.get("https://www.saucedemo.com/")
    context.login_page=LoginPage(context.driver)
@when('user enters valid credentials')
def enter_valid_credentials(context):
    context.login_page.login("standard_user","secret_sauce")
@then('user should be redirected to products')
def verify_products_page(context):
    assert "inventory" in context.driver.current_url