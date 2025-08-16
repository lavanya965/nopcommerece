import pytest
from pytest_metadata.plugin import metadata_key
from selenium import webdriver

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome",
                     help="Select which browser to use: chrome or firefox")

@pytest.fixture()
def browser(request):
     return request.config.getoption("browser")




@pytest.fixture
def setup(browser):
    global driver
    if browser == "chrome":

        driver = webdriver.Chrome()
    elif browser == "firefox":
        driver = webdriver.Firefox()
    elif browser == "edge":
        driver = webdriver.Edge()
    else:
        raise ValueError("unsupported browser")
    return driver

#hook for adding env info in html report
def pytest_configure(config):
    config.stash[metadata_key]['Project Name'] = "Ecommerce Project, nopcommerce"
    config.stash[metadata_key]['Project Version'] = "0.1.0"
    config.stash[metadata_key]['Tester Name'] = "Parag"

# hook for delete/modify env info in html report
def pyest_metadata(metadata):
    metadata.pop('JAVA_HOME', None)
    metadata.pop('Plugins', None)