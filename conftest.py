import pytest
from selenium import webdriver
from data.urls import HOME_PAGE_URL


@pytest.fixture(scope='class')
def driver():
    driver = webdriver.Firefox()
    driver.get(HOME_PAGE_URL)

    yield driver

    driver.quit()