from behave import then, when

from pages.product_details import ProductDetailsPage


@when('I open the listing for "{title}"')
def open_listing(context, title):
    context.listing_title = title
    context.listing_price, context.listing_brand = context.catalog.open_product(title)


@then("the product details match the selected listing")
def check_identity(context):
    context.details = ProductDetailsPage(context.catalog.page)
    context.details.expect_identity(context.listing_title, context.listing_price)


@then('the product details show its image, brand, and description "{description}"')
def check_information(context, description):
    context.details.expect_information(context.listing_title, context.listing_brand, description)
