import pytest
from selenium import webdriver

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="edge")

@pytest.fixture
def a(request):
    browser = request.config.getoption("--browser")

    if browser == "chrome":
        dr = webdriver.Chrome()
    elif browser == "firefox":
        dr = webdriver.Firefox()
    elif browser == "edge":
        dr = webdriver.Edge()
    else:
        raise ValueError("❌ Unsupported browser")

    dr.maximize_window()
    yield dr
    dr.quit()