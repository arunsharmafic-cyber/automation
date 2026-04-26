

from selenium import webdriver
def test_launch_the_browser():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://www.Selenium.dev/")
    print(driver.title)
    assert driver.title == "Selenium"


