from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class Login_Admin_Page:
    textbox_username_xpath = "//input[@name='username']"
    textbox_password_xpath = "//input[@name='password']"
    btn_login_xpath = "//button[@type='submit']"

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def _get_element(self, by, locator):
        return self.wait.until(EC.visibility_of_element_located((by, locator)))

    def enter_username(self, username):
        username_we = self._get_element(By.XPATH, self.textbox_username_xpath)
        username_we.clear()
        username_we.send_keys(username)

    def enter_password(self, password):
        password_we = self._get_element(By.XPATH, self.textbox_password_xpath)
        password_we.clear()
        password_we.send_keys(password)

    def click_login(self):
        login_btn = self._get_element(By.XPATH, self.btn_login_xpath)
        login_btn.click()
