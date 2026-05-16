import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = BASE_DIR / "reports"
SCREENSHOTS_DIR = BASE_DIR / "screenshots"

BASE_URL = "https://sauce-demo.myshopify.com"
WAIT_SECONDS = 20

TEST_EMAIL = os.getenv("TEST_EMAIL", "pallaviarrya6@gmail.com")
TEST_PASSWORD = os.getenv("TEST_PASSWORD", "Pallavi1234")

PRODUCT_URL = f"{BASE_URL}/collections/frontpage/products/grey-jacket"
PRODUCT_NAME = "Grey jacket"
