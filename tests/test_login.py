from utils.selenium_utils import login
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_login_success(driver):
    """Automatización del login y validación del inventario."""
    login(driver)
    wait = WebDriverWait(driver, 10)
    assert "/inventory.html" in driver.current_url, f"URL incorrecta: {driver.current_url}"
    title_el = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "title")))
    assert "product" in title_el.text.lower()