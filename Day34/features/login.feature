Feature: Login functionality

Scenario: successful login

Given user open login page
When user enters valid credentials
Then user should be redirected to products
