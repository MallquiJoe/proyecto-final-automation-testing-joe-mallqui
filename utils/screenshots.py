import os
from datetime import datetime

SCREENSHOT_DIR = os.path.join(os.getcwd(), "screenshots")
os.makedirs(SCREENSHOT_DIR, exist_ok=True)

def take_screenshot(driver, test_name="screenshot"):
    ts = datetime.now().strftime("%Y%m%d_%H%M%S") #El formato para la fecha
    filename = f"{test_name}_{ts}.png"
    path = os.path.join(SCREENSHOT_DIR, filename)
    driver.save_screenshot(path)
    return path