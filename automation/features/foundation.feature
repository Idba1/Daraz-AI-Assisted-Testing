@offline
Feature: Offline automation foundation

  @FW_001
  Scenario: Reject a base URL outside the approved homepage
    Given an unapproved base URL
    Then target validation rejects the URL without revealing it

  @FW_002
  Scenario: Reject live scenarios at the offline gate
    Given a scenario tagged for both offline and live execution
    Then the offline gate rejects the scenario

  @FW_003
  Scenario: Open a local product fixture in isolated Chrome
    Given the offline product fixture is loaded
    Then the product title and displayed price are visible
