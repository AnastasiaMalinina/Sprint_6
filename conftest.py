import pytest
from selenium import webdriver


@pytest.fixture(scope='class')
def driver():
    driver = webdriver.Firefox()
    driver.get('https://qa-scooter.education-services.ru/')

    yield driver

    driver.quit()