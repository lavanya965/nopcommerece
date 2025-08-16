import random
import string
import time

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

from Base_Pages.login_adminpage import Login_Admin_Page
from utilites.read_properties import Read_Config
from utilites.custom_logger import Log_Maker
from Base_Pages.Add_Customer_Page import Add_Customer_Page

class Test_03_Add_New_Customer:
    admin_page_url = Read_Config.get_admin_page_url()
    username = Read_Config.get_username()
    password = Read_Config.get_password()
    logger = Log_Maker.log_gen()

    @pytest.mark.regression
    def test_add_new_customer(self,setup):
        self.logger.info("***********test_add_new_customer*********")
        self.driver = setup
        self.driver.implicitly_wait(5)
        self.driver.get(self.admin_page_url)
        self.admin_lp = Login_Admin_Page(self.driver)
        self.admin_lp.enter_username(self.username)
        self.admin_lp.enter_password(self.password)
        self.admin_lp.click_button_login()
        self.logger.info("******************Login successfull************")
        self.add_customer = Add_Customer_Page(self.driver)
        self.add_customer.click_customers()
        self.add_customer.click_customers_from_menu_options()
        self.add_customer.click_addnew()
        self.logger.info("**************providing customer details************")
        email = generate_random_email()
        self.add_customer.enter_email(email)
        self.add_customer.enter_password("Test123")
        self.add_customer.enter_fname("Jack")
        self.add_customer.enter_lname("John")
        self.add_customer.select_gender("Male")
        self.add_customer.enter_dob("11/11/2021")
        self.add_customer.enter_companyname("My Company")
        self.add_customer.select_txt_exempt()
        self.add_customer.select_newsletter("Test store 2")
        self.add_customer.select_customer_role("Guests")
        self.add_customer.select_manager_vendar("Vendor 1")
        self.add_customer.enter_admin_comments("This is admin comment")
        self.add_customer.click_save()
        time.sleep(10)

        customer_add_success_text = "The new customer has been added successfully"
        success_text = self.driver.find_element(By.XPATH,"//div[@class='content-wrapper']/div[1]").text
        if customer_add_success_text in success_text:
            assert True
            self.logger.info("**********test passed*************")
        else:
            self.logger.info("************Test Failed******************")
            self.driver.save_screenshot(".\\screenshots\\test_add_new_customer.png")
            self.driver.close()
            assert False






def generate_random_email():
    username = ''.join(random.choice(string.ascii_uppercase + string.digits, k=8))
    domain = random.choice(['gmail.com', 'yahoo.com','outlook.com'])
    return f'{username} @ {domain}'