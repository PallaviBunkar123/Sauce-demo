import pytest


@pytest.mark.skip(reason="Login skipped — Shopify CAPTCHA blocks automation. Use guest cart tests.")
def test_successful_login():
    pass
