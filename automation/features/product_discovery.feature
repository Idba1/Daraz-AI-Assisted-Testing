@offline @F_01
Feature: Product Discovery against the offline fixture

  Background:
    Given the offline catalog is open
    When I search the catalog for "headphones"

  @TC_001 @AC_01
  Scenario: Search returns relevant products for a valid keyword
    Then the displayed titles are a nonempty sample relevant to "headphones"

  @TC_002 @AC_02
  Scenario: Open the second results page
    When I open results page 2
    Then results page 2 is active and displays a different set of products

  @TC_005 @AC_05
  Scenario: Filter results by an available brand
    When I select the catalog brand "Hoco"
    Then the brand "Hoco" is active and all displayed products match it

  @TC_008 @AC_08
  Scenario: Sort results by increasing price
    When I sort the catalog by price low to high
    Then displayed prices are non-decreasing and the results include a different page sample
