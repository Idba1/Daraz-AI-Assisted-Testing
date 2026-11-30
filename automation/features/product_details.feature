@offline @F_02
Feature: Product Details against the offline fixture

  @TC_010 @AC_10 @AC_11
  Scenario: Open the selected search result and verify its information
    Given the offline catalog is open
    When I search the catalog for "headphones"
    And I open the listing for "Studio headphones"
    Then the product details match the selected listing
    And the product details show its image, brand, and description "Over-ear wired headphones with a padded headband."
