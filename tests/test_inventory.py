from utils.selenium_utils import login, find_first_product
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_inventory_navigation(driver):
    login(driver)
    wait = WebDriverWait(driver, 10)
    title_el = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "title")))
    assert "product" in title_el.text.lower()

    first = find_first_product(driver)
    assert first["name"]
    assert first["price"]
    print(f"Primer producto: {first['name']} - {first['price']}")

    menu = driver.find_element(By.ID, "react-burger-menu-btn")
    assert menu.is_displayed()