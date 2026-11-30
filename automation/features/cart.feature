@offline @F_03
Feature: Shopping Cart against the offline fixture

  @TC_012 @AC_13
  Scenario: Add a product configuration to the cart
    Given the offline cart starts with the "empty" baseline
    When I add the fixture product "Studio headphones" in "Black"
    Then the cart shows confirmation and the added item at quantity one
    And removing the test item restores the baseline

  @TC_017 @AC_18
  Scenario: Update quantity and calculate subtotal with an unrelated item present
    Given the offline cart starts with the "existing-item" baseline
    When I add the fixture product "Studio headphones" in "Black"
    And I select the test item with quantity 3
    Then the selected subtotal equals its displayed unit price times 3
    And removing the test item restores the baseline

  @TC_019 @AC_20
  Scenario: Remove the final test item from a previously empty cart
    Given the offline cart starts with the "empty" baseline
    When I add the fixture product "Studio headphones" in "Black"
    Then removing the test item restores the baseline
