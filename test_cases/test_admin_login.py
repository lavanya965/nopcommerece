import pytest
from utilites.custom_logger import Log_Maker
from selenium import webdriver
from selenium.webdriver.common.by import By
from utilites.read_properties import Read_Config
from Base_Pages.login_adminpage import Login_Admin_Page


class Test_01_Admin_Login:
    admin_page_url = Read_Config.get_admin_page_url()
    username = Read_Config.get_username()
    password = Read_Config.get_password()
    invalid_username = Read_Config.get_invalid_username()
    logger = Log_Maker.log_gen()
    @pytest.mark.regression
    def test_title_verification(self,setup):
        self.logger.info("**********Test_01_Admin_Login**************")
        self.logger.info("**************test_title_verification*******************")
        self.driver = setup
        self.driver.get(self.admin_page_url)
        self.driver.maximize_window()
        self.driver.implicitly_wait(5)
        act_title = self.driver.title
        expected_title = "nopCommerce demo store. Login"

        if expected_title == act_title:
            self.logger.info("**************verification successful*******************")
            assert True
            self.driver.close()

        else:
            self.logger.info("**************verification failed *******************")
            self.driver.save_screenshot(".\\screenshots\\test_title_verification.png")
            self.driver.close()
            assert False

    @pytest.mark.regression
    @pytest.mark.sanity
    def test_valid_admin_login(self,setup):
        self.logger.info("***********Test_01_Admin_Login***************")
        self.logger.info("**************test_valid_admin_login***************")
        self.driver = setup
        self.driver.get(self.admin_page_url)
        self.driver.maximize_window()
        self.admin_lp = Login_Admin_Page(self.driver)
        self.admin_lp.enter_username(self.username)
        self.admin_lp.enter_password(self.password)
        self.admin_lp.click_button_login()
        act_dashboard_text = self.driver.title
        if act_dashboard_text == 'Dashboard / nopCommerce administration':
            assert True
            self.driver.close()
        else:
            self.driver.save_screenshot(".\\screenshots\\test_valid_admin_login.png")

            self.driver.close()
            assert False

    @pytest.mark.regression
    def test_invalid_admin_login(self,setup):
        self.driver = setup
        self.driver.get(self.admin_page_url)
        self.driver.maximize_window()
        self.admin_lp = Login_Admin_Page(self.driver)
        self.admin_lp.enter_username(self.invalid_username)
        self.admin_lp.enter_password(self.password)
        self.admin_lp.click_button_login()
        error_message = self.driver.find_element(By.XPATH,'//*[@id="main"]/div/div/div/div[2]/div[1]/div/form/div[1]/ul/li').text
        if error_message == 'No customer account found':
            assert True
            self.driver.close()
        else:
            self.driver.save_screenshot(".\\screenshots\\test_invalid_admin_login.png")

            self.driver.close()
            assert False





