import os
import pytest
from selenium import webdriver


@pytest.fixture
def c(request):
    driver = webdriver.Chrome()
    driver.maximize_window()
    request.node.driver = driver   # attach driver to test item
    yield driver
    driver.quit()


# Register the HTML plugin
def pytest_configure(config):
    global pytest_html
    pytest_html = config.pluginmanager.getplugin("html")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    """Take a screenshot and embed it in the HTML report on failure."""
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, "extra", [])

    if report.when == "call" and report.failed:
        driver = getattr(item, "driver", None)  # get driver from test item
        if driver:
            reports_dir = os.path.join(os.path.dirname(__file__), "reports")
            os.makedirs(reports_dir, exist_ok=True)

            # filename = test name based
            test_name = report.nodeid.replace("::", "_").replace("/", "_").replace("\\", "_")
            file_name = os.path.join(reports_dir, test_name + ".png")

            driver.save_screenshot(file_name)

            if os.path.exists(file_name):
                html_report_path = item.config.option.htmlpath
                relative_path = os.path.relpath(file_name, os.path.dirname(html_report_path))

                html = f'<div><img src="{relative_path}" alt="screenshot" style="width:304px;height:228px;" ' \
                       f'onclick="window.open(this.src)" align="right"/></div>'
                extra.append(pytest_html.extras.html(html))

        report.extra = extra