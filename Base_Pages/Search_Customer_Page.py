import time
from selenium import webdriver
from selenium.webdriver.common.by import By


class Search_Customer_Page:
    text_email_id = ""
    text_firstname_id = ""
    text_lastname_id = ""
    btn_search_id = ""
    text_cnpname_id = ""
    rows_table_xpath = ""
    colummns_table_xpath = ""


    def __init__(self, driver):
        self.driver = driver

    def enter_customer_email(self,email):
        self.driver.find_element(By.ID, self.text_email_id).clear()
        self.driver.find_element(By.ID,self.text_email_id).send_keys(email)

    def enter_customer_firstname(self,fname):
        self.driver.find_element(By.ID, self.text_firstname_id).clear()
        self.driver.find_element(By.ID, self.text_firstname_id).send_keys(fname)

    def enter_customer_lastname(self,lname):
        self.driver.find_element(By.ID, self.text_lastname_id).clear()
        self.driver.find_element(By.ID, self.text_lastname_id).send_keys(lname)

    def enter_customer_cnpname(self,comp_name):
        self.driver.find_element(By.ID, self.text_cnpname_id).clear()
        self.driver.find_element(By.ID, self.text_cnpname_id).send_keys(comp_name)

    def click_search_button(self):
        self.driver.find_element(By.ID, self.btn_search_id).click()

    def get_results_table_rows(self):
        return len(self.driver.find_elements(By.XPATH, self.rows_table_xpath))
    def get_results_table_columns(self):
        return len(self.driver.find_element(By.XPATH,self.colummns_table_xpath))

    def search_customer_by_email(self,email):
        email_present_flag = False
        for r in range(1,self.get_results_table_rows()+1):
            cus_email = self.driver.find_element(By.XPATH,"//table[@id='customers-grid']/tbody//tr['+str(r)+']/td[2]").text
            if cus_email == email:
                email_present_flag = True
                break
        return email_present_flag
    def search_customer_by_name(self,name):
        name_present_flag = False
        for r in range(1,self.get_results_table_rows()+1):
            cus_name = self.driver.find_element(By.XPATH,"//table[@id='customers-grid']/tbody//tr['+str(r)+']/td[3]").text
            if cus_name == name:
                name_present_flag = True
                break

        return name_present_flag
    def search_customer_by_company(self,company_name):
        company_name_present_flag = False
        for r in range(1,self.get_results_table_rows()+1):
            cus_company = self.driver.find_element(By.XPATH,"//table[@id='customers-grid']/tbody//tr['+str(r)+']/td[5]").text
            if cus_company == company_name:
                company_name_present_flag = True
                break

        return company_name_present_flag

