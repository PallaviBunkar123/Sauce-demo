from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage


def test_successful_checkout(driver):
    inventory_page = InventoryPage(driver)

    # Add product → refresh → click My Cart
    inventory_page.add_product_to_cart()
    inventory_page.refresh_and_click_my_cart()

    cart_page = CartPage(driver)
    assert cart_page.has_product(), "Product must be in cart before checkout"

    cart_page.click_checkout()

    checkout_page = CheckoutPage(driver)
    assert checkout_page.is_loaded(), "Checkout page did not open"
