import time

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

import  pytest
from selenium.webdriver.common.by import By

from Base_pages.Admin_login_page import Login_Admin_Page


class Test_Admin_Login:
    admin_url="https://admin-demo.nopcommerce.com/login?returnUrl=%2F"
    demo_url="https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
    username="Admin"
    password="admin123"

    def test_title_validation(self):
        self.driver=webdriver.Chrome()
        self.driver.get(self.admin_url)
        exp_title="nopCommerce demo store. Login"
        act_title=self.driver.title
        if exp_title==act_title:
            time.sleep(2)
            print("Title of the page is: ",act_title)
            self.driver.close()
            assert True
        else:
            self.driver.close()
            assert False



    def test_valid_login(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get(self.demo_url)
        self.driver.implicitly_wait(10)

        self.admin_lp = Login_Admin_Page(self.driver)
        self.admin_lp.enter_username(self.username)
        self.admin_lp.enter_password(self.password)
        self.admin_lp.click_login()

        # wait for dashboard element
        time.sleep(3)
        dashboard_text = self.driver.find_element(
            By.XPATH, "//h6[@class='oxd-text oxd-text--h6 oxd-topbar-header-breadcrumb-module']"
        ).text

        if dashboard_text == "Dashboard":
            print("✅ Login Successful")
            self.driver.close()
            assert True
        else:
            print("❌ Login Failed")
            self.driver.close()
            assert False





