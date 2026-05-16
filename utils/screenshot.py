from datetime import datetime

from utils.config import SCREENSHOTS_DIR


def take_screenshot(driver, name: str, status: str = "done") -> str:
    SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = SCREENSHOTS_DIR / f"{name}_{status}_{timestamp}.png"
    driver.save_screenshot(str(path))
    return str(path)
