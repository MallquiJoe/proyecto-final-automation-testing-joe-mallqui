import pytest
from utils.driver_factory import create_chrome_driver
from utils.screenshots import take_screenshot

@pytest.fixture
def driver(request):
    driver = create_chrome_driver(headless=True)
    yield driver
    driver.quit()

def pytest_runtest_makereport(item, call):
    # hook para tomar screenshot al fallar
    if call.when == "call":
        outcome = call.excinfo
        if outcome is not None:
            # test falló
            driver = item.funcargs.get("driver")
            if driver:
                test_name = item.name
                path = take_screenshot(driver, test_name)
                # adjuntar path en log (pytest-html podrá leerlo si se configura)
                print(f"[SCREENSHOT SAVED] {path}")