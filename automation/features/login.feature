@offline @F_03
Feature: Authentication against the offline fixture

  @AUTH_002
  Scenario: The sign-in form exposes normal login controls
    Given the offline sign-in form is open
    Then the email, masked password, and sign-in controls are visible

  @AUTH_004
  Scenario: Missing and placeholder credentials block sign-in before browser interaction
    Given offline credential inputs are missing or contain placeholders
    Then configuration blocks sign-in for each input

  @AUTH_005
  Scenario: A normal fixture login exposes a signed-in state
    Given the offline sign-in form is open
    When I submit the standard fixture login
    Then the fixture displays the signed-in state

  @FW_AUTH_CHALLENGE
  Scenario: The login flow stops at a verification challenge
    Given the offline sign-in form is open
    When I submit the fixture login that requires verification
    Then sign-in stops at the visible verification challenge
