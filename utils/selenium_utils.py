from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://www.saucedemo.com"


def login(driver, username="standard_user", password="secret_sauce", timeout=10):
    """Realiza el login en saucedemo.com ."""
    driver.get(BASE_URL)
    wait = WebDriverWait(driver, timeout)

    # Espera que se carguen los datos en los campos
    user_input = wait.until(EC.presence_of_element_located((By.ID, "user-name")))
    pw_input = driver.find_element(By.ID, "password")
    login_btn = driver.find_element(By.ID, "login-button")

    user_input.clear()
    user_input.send_keys(username)
    pw_input.clear()
    pw_input.send_keys(password)
    login_btn.click()

    wait.until(EC.url_contains("/inventory.html"))
    wait.until(EC.presence_of_element_located((By.CLASS_NAME, "title")))


def find_first_product(driver, timeout=10):
    """Devuelve el primer producto visible (nombre, precio y botón agregar)."""
    wait = WebDriverWait(driver, timeout)
    inventory_items = wait.until(
        EC.presence_of_all_elements_located((By.CLASS_NAME, "inventory_item"))
    )
    first = inventory_items[0]
    name = first.find_element(By.CLASS_NAME, "inventory_item_name").text
    price = first.find_element(By.CLASS_NAME, "inventory_item_price").text
    add_btn = first.find_element(By.TAG_NAME, "button")
    return {
        "element": first,
        "name": name,
        "price": price,
        "add_button": add_btn,
    }


def go_to_cart(driver, timeout=10):
    """Navega hacia el  carrito y espera que cargue."""
    wait = WebDriverWait(driver, timeout)
    cart_container = wait.until(EC.element_to_be_clickable((By.ID, "shopping_cart_container")))
    cart_container.click()
    wait.until(EC.url_contains("/cart.html"))


def get_cart_items(driver, timeout=10):
    """Devuelve la lista de los productos que esten en el carritpo."""
    wait = WebDriverWait(driver, timeout)
    items = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "cart_item")))
    result = []
    for it in items:
        name = it.find_element(By.CLASS_NAME, "inventory_item_name").text
        price = it.find_element(By.CLASS_NAME, "inventory_item_price").text
        result.append({"name": name, "price": price})
    return result