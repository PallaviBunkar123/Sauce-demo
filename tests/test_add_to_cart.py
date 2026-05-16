from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage


def test_add_product_to_cart(driver):
    inventory_page = InventoryPage(driver)

    # Add product, refresh, then click My Cart
    inventory_page.add_product_to_cart()
    inventory_page.refresh_and_click_my_cart()

    cart_page = CartPage(driver)
    assert "/cart" in driver.current_url
    assert cart_page.has_product(), "Grey jacket not found in cart"
