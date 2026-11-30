@live_public @daraz @public @readonly
Feature: Daraz Bangladesh public functional checks

  @TC_001 @AC_01
  Scenario: Search for a headphone
    Given the public Daraz homepage is open
    When I submit the public keyword "headphone"
    Then the public results include relevant headphone listings

  @TC_002 @AC_02
  Scenario: Open the second page
    Given the public Daraz homepage is open
    When I submit the public keyword "headphone"
    Then the public catalog moves to page two

  @TC_003 @AC_03
  Scenario: Observe results for an invalid keyword
    Given the public Daraz homepage is open
    When I submit the public keyword "hhhhzzqqxyz"
    Then the public catalog shows listings or an explicit empty state

  @TC_004 @AC_04
  Scenario: Observe an empty search
    Given the public Daraz homepage is open
    When I submit the public keyword ""
    Then the public storefront still exposes its search controls

  @TC_005 @AC_05
  Scenario: Filter by brand and price
    Given the public Daraz homepage is open
    When I submit the public keyword "headphone"
    Then the public filters show the selected brand and price range

  @TC_006 @AC_06
  Scenario: Verify multiple brand selections
    Given the public Daraz homepage is open
    When I submit the public keyword "headphone"
    Then both public brand controls remain selected

  @TC_007 @AC_07
  Scenario: Observe a reversed price range
    Given the public Daraz homepage is open
    When I submit the public keyword "headphone"
    Then the catalog exposes its reversed price-range response

  @TC_008 @AC_08
  Scenario: Verify both price sort directions
    Given the public Daraz homepage is open
    When I submit the public keyword "headphone"
    Then the public comparable prices follow both sort directions

  @TC_009 @AC_09
  Scenario: Compare result counts before and after sorting
    Given the public Daraz homepage is open
    When I submit the public keyword "headphone"
    Then I record the public result counts before and after sorting

  @TC_010 @AC_10 @AC_11
  Scenario: Open a matching product details page
    Given the public Daraz homepage is open
    When I submit the public keyword "headphone"
    Then the first public listing opens matching product details

  @AUTH_001 @AUTH_002
  Scenario: Open the visible guest login form without entering credentials
    Given the public Daraz homepage is open
    Then the public login entry opens a password form
