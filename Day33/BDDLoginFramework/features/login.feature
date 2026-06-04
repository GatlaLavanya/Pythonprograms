Feature: Login functionality

Scenario: Valid login

Given user launches browser
When user enters username "standard_user"
And user enters password "secret_sauce"
And user clicks login button
Then products page should be displayed
And close browser