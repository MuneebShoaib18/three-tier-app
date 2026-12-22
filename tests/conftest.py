import os

import pytest
from selenium import webdriver


@pytest.fixture
def page():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1280,900")
    driver = webdriver.Chrome(options=options)
    driver.get(os.environ.get("APP_URL", "http://localhost"))
    yield driver
    driver.quit()
