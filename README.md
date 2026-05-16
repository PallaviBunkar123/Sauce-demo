# saucedemo-automation

Automation for [Sauce Demo](https://sauce-demo.myshopify.com/) using Python, Selenium, and Page Object Model.

## Project structure

```
saucedemo-automation/
├── tests/
│   ├── test_login.py
│   ├── test_add_to_cart.py
│   └── test_checkout.py
├── pages/
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── utils/
│   ├── driver_factory.py
│   ├── config.py
│   └── screenshot.py
├── reports/
├── screenshots/
├── requirements.txt
├── pytest.ini
├── conftest.py
└── README.md
```

---

## Step 1 — Install Dependencies

**Prerequisites:** Python 3.10+ and Google Chrome browser installed.

Open terminal in the project folder and run:

```powershell
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

**Packages installed (`requirements.txt`):**

| Package | Version |
| selenium | 4.21.0 |
| pytest | 8.2.0 |
| pytest-html | 4.1.1 |
| webdriver-manager | 4.0.1 |

---

## Step 2 — Configure Login

Copy `.env.example` to `.env` and set your account details:
TEST_EMAIL=pallaviarrya6@gmail.com
TEST_PASSWORD=Pallavi1234


Register first at https://sauce-demo.myshopify.com/account/register if you do not have an account.

## Step 3 — Run Tests

**Run all tests:**

```powershell
.\venv\Scripts\activate
pytest
```

**Run one test:**

```powershell
pytest tests/test_login.py
pytest tests/test_add_to_cart.py
pytest tests/test_checkout.py
```

**HTML report with screenshots** — after each test (pass or fail), a screenshot is saved in `screenshots/` and embedded in `reports/report.html`.

**Quick run:**

```powershell
.\run_tests.ps1
```

---

## Test scenarios

| Test | What it does |
|------|----------------|
| `test_add_product_to_cart` | Add Grey jacket → open cart (no login) |
| `test_successful_checkout` | Add to cart → checkout page (no login) |
| `test_successful_login` | Skipped (CAPTCHA on automated login) |

**Note:** Cart and checkout run as **guest** — no login, no CAPTCHA.

---

## Login credentials

- **Email:** `pallaviarrya6@gmail.com`  
- **Password:** `Pallavi1234`
