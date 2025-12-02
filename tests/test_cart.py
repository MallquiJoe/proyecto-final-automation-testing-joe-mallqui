from utils.selenium_utils import login, find_first_product, go_to_cart, get_cart_items
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

def test_add_product_to_cart(driver):
    login(driver)
    wait = WebDriverWait(driver, 10)
    first = find_first_product(driver)
    first["add_button"].click()
    badge = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "shopping_cart_badge")))
    assert badge.text == "1"

    go_to_cart(driver)
    cart_items = get_cart_items(driver)
    assert any(first["name"] == it["name"] for it in cart_items)