from behave import *
from utilities.driver_factory import get_driver
from pages.login_page import LoginPage
from pages.products_page import productspage
@given('user launches browser')
def step_launch_browser(context):
    context.driver = get_driver()
    context.driver.get("https://www.saucedemo.com/")
@when('user enters username "{username}"')
def step_username(context,username):
    LoginPage(context.driver).enter_username(username)
@when('user enters password "{password}"')
def step_password(context, password):
    LoginPage(context.driver).enter_password(password)
@when('user clicks login button')
def step_login(context):
    LoginPage(context.driver).click_login()
@then('products page should be displayed')
def step_validate(context):
   assert productspage(context.driver).verify_products_page()
@then('close browser')
def step_close(context):
    context.driver.quit()


